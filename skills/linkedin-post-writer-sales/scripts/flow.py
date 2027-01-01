#!/usr/bin/env python3
"""Step gate for the LinkedIn post-writing workflow.

The agent runs this script at every step. It refuses a step whose earlier
steps are neither done nor explicitly skipped, records every skip with its
reason, and prints the progress line the agent must show to the author.

Steps that belong to the author need the author's own words: record each
author message with `author`, then quote it with --answer. Consent steps
(save, attach, write, update) only accept a quote given after the question
was asked, so an old "yes" cannot be reused. The material step needs a who,
a what and a when quoted from the author's messages or from a documented
source recorded with `source`. Author steps marked autoskip may be skipped
with a reason (said to the author) when the skill's own condition is met.

Each skill keeps its own flow (default id: the skill's folder name), so a
skill called in the middle of another does not erase the caller's flow.

State: ~/.cache/barakasocial/flow/<id>.json (override: BARAKASOCIAL_FLOW_DIR).

Usage:
  flow.py start <mode> [--id ID]           modes: see this skill's flow.json
  flow.py author "<author message>" [--id ID]
  flow.py preview save|attach --scope JSON   bind the next reply to this exact preview
  flow.py done save|attach --scope JSON --answer MESSAGE   after rechecking the same scope
  flow.py source "<excerpt of a documented source, with its reference>" [--id ID]
  flow.py done <step> [--note T] [--answer QUOTE] [--who Q --what Q --when Q] [--id ID]
  flow.py skip <step> --reason TEXT [--answer QUOTE] [--id ID]
  flow.py back <step> [--answer QUOTE] [--id ID]   loop declared in flow.json ("loops"):
                                           resets that step and every later one
  flow.py offer <choice> [<choice> ...] [--id ID]   author step with declared "choices" in
                                           flow.json: the next steps offered, recommended first;
                                           prints the line to show the author
  flow.py done <step> --choice <id|number> --answer QUOTE   the author's pick among the offered
                                           choices (a bare "go" is not a pick: it asks for the
                                           native question card)
  flow.py stop --reason TEXT [--id ID]
  flow.py status [--id ID]

Every done/skip line carries the trail of the whole mode (✓ done, – skipped,
● current, ○ to do) so the author always sees where the work stands.
"""
import argparse
import json
import os
import re
import sys
import time
from pathlib import Path

FLOW = json.loads((Path(__file__).with_name("flow.json")).read_text())
DEFAULT_ID = Path(__file__).resolve().parent.parent.name
STATE_DIR = Path(os.environ.get("BARAKASOCIAL_FLOW_DIR", Path.home() / ".cache/barakasocial/flow"))


def norm(s):
    s = s.replace("\u2019", "'").replace("\u00a0", " ").lower()
    return re.sub(r"\s+", " ", s).strip(" .,;:!?«»\"'")


def state_path(flow_id):
    return STATE_DIR / f"{flow_id}.json"


def load(flow_id):
    p = state_path(flow_id)
    if not p.exists():
        sys.exit(f"GATE: no flow '{flow_id}'. Run: flow.py start <mode>")
    state = json.loads(p.read_text())
    if state.get("mode") not in FLOW["modes"]:
        sys.exit(f"GATE: flow '{flow_id}' belongs to another skill (mode '{state.get('mode')}'). "
                 f"Run flow.py from this skill's own folder without --id.")
    return state


def save(state):
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    state_path(state["id"]).write_text(json.dumps(state, ensure_ascii=False, indent=2))


def label(step):
    return FLOW["steps"][step]["label"]


def trail(state):
    steps = FLOW["modes"][state["mode"]]["steps"]
    cur = next((s for s in steps if s not in state["steps"]), None)
    parts = []
    for s in steps:
        st = state["steps"].get(s)
        mark = ("✓" if st["status"] == "done" else "–") if st else ("●" if s == cur else "○")
        parts.append(f"{mark} {label(s)}")
    return " › ".join(parts)


GO = {"go", "ok", "oui", "yes", "vas-y", "vas y", "d'accord", "go!", "ok go"}


def offer_line(step, offered):
    choices = FLOW["steps"][step]["choices"]
    items = [f"{i}. {choices[c]['label']}{' (recommandé)' if i == 1 else ''}" for i, c in enumerate(offered, 1)]
    return ("Suite possible : " + " · ".join(items)
            + ". Regardez, puis dites go ou donnez votre choix.")


def line(state, step=None, mark=""):
    steps = FLOW["modes"][state["mode"]]["steps"]
    if step is None:
        nxt = next((s for s in steps if s not in state["steps"]), None)
        if nxt is None:
            return f"Flow « {FLOW['modes'][state['mode']]['label']} » terminé."
        i = steps.index(nxt) + 1
        return f"Étape {i}/{len(steps)} · {label(nxt)} : {FLOW['steps'][nxt]['do']}"
    i = steps.index(step) + 1
    return f"Étape {i}/{len(steps)} · {label(step)} {mark} ({trail(state)})"


def quoted(state, q, what, since=0, sources=False):
    texts = state.get("author", [])[since:]
    # Short replies such as 'go' or '1' are admissible only as whole messages
    # sent since the current question was asked, never reused from earlier.
    fresh = state.get("author", [])[state.get("cursor", 0):]
    if q and norm(q) and len(norm(q)) < 3 and any(norm(q) == norm(text) for text in fresh):
        return
    if not q or len(norm(q)) < 3:
        sys.exit(f"GATE: {what} needs a quote of the author's own words (--answer).")
    if sources:
        texts = texts + state.get("sources", [])
    if norm(q) not in norm(" ".join(texts)):
        where = "the author's messages recorded since this question was asked" if since else "the author's recorded messages"
        sys.exit(
            f"GATE: « {q} » is not in {where}{' or recorded sources' if sources else ''}. Record each author "
            f"message with flow.py author \"...\" and quote it exactly. If the author has not answered yet, "
            f"ask the question, end your turn and wait for the answer."
        )


def media_scope(raw, step):
    try:
        data = json.loads(raw)
    except ValueError:
        sys.exit("GATE: expected a JSON preview scope.")
    fields = {"target", "revision", "file", "text", "rights", "status", "media"}
    if step == "attach":
        fields.add("pending")
    if isinstance(data, dict) and "postNumber" in data:
        fields.add("postNumber")
        if not re.fullmatch(r"[1-9][0-9]{0,14}", str(data["postNumber"])):
            sys.exit("GATE: invalid post number.")
        if "destinationId" in data:
            fields.add("destinationId")
    if (not isinstance(data, dict) or set(data) != fields
            or not all(isinstance(v, str) and v.strip() for v in data.values())
            or data["status"] != "draft" or data["media"] != "empty"
            or data["rights"] not in ("supplied", "compatible", "unknown-warned")
            or not all(re.fullmatch(r"[0-9a-f]{64}", data[k]) for k in ("file", "text"))):
        sys.exit("GATE: incomplete or ineligible preview; no transfer.")
    return data


def preview(state, steps, step, raw):
    current = next((s for s in steps if s not in state["steps"]), None)
    # A final, checked gallery can already include the upload question.
    early = step == "save" and current == "choice" and "save" not in state["steps"]
    if "attach" not in steps or (step != current and not early) or step not in ("save", "attach"):
        sys.exit("GATE: preview requires the current media save or attach step.")
    scope = media_scope(raw, step)
    if step == "attach":
        staged = state["steps"]["save"].get("scope")
        if staged != {k: v for k, v in scope.items() if k != "pending"}:
            sys.exit("GATE: changed upload or draft; stop and recheck.")
    state["preview"] = {"step": step, "scope": scope, "at": time.time(),
                        "cursor": len(state["author"]), "early": early}
    state["cursor"] = len(state["author"])
    save(state)
    print(line(state))


def check_action(state, step, answer, raw, rec):
    # The host must still interpret the full message and check the live target.
    words = norm(answer)
    if (not state["author"] or answer != state["author"][-1]
            or words in {"go", "ok go", "ok", "stop", "cancel", "annuler", "annule", "no", "non"}
            or re.fullmatch(r"[a-z]?\d+", words)
            or re.search(r"\b(non|annule|stop|cancel|no|pas|not|never)\b", words)):
        sys.exit("GATE: need the latest complete explicit action, not a selection or refusal.")
    shown = state.get("preview")
    if step == "attach" and state["steps"].get("save", {}).get("status") != "done":
        sys.exit("GATE: no approved upload.")
    if not shown and not raw and not (step == "attach" and state["steps"].get("save", {}).get("scope")):
        return  # ordinary fresh consent, never a shortcut
    if (not shown or shown["step"] != step or not 0 <= time.time() - shown["at"] < 600
            or media_scope(raw, step) != shown["scope"]):
        sys.exit("GATE: missing, changed or expired preview; stop and recheck.")
    if shown["early"] and not re.search(r"\b(enregistre|dépose|joins|ajoute|upload|save|attach|add)\b", words):
        sys.exit("GATE: a gallery choice alone is not a request to transfer.")
    rec.update(scope=shown["scope"], preview_at=shown["at"])
    state.pop("preview")


def approved_add(scope, request, tools):
    """Prepare one item only. The client verifies intent, policy and the live schema."""
    words = norm(request)
    if (not scope or "postNumber" not in scope or scope["rights"] == "unknown-warned"
            or "attach_approved_images" not in tools or not 3 <= len(request) <= 500
            or "?" in request or re.search(r"\b(ne|sans|jamais|retire|supprime|remplace|publie|programme|envoie|"
                                           r"refuse|annule|stop|non|pas|si|sauf|attends|cancel|except|unless|if|"
                                           r"remove|delete|replace|publish|schedule|send|don't|do not|without)\b", words)
            or not re.match(r"^(?:[a-z]?\d+[, :]+)?(?:(?:oui|yes|please|merci de)[, ]+)?"
                            r"(?:(?:enregistre|save)\b.*?\b(?:et|and) )?"
                            r"(?:joins|joindre|ajoute|ajouter|associe|attache|attach|add)\b|"
                            r"^(?:enregistre|save)\b.*\b(?:avec|with)\b.*\b(?:image|photo|visuel)\b", words)):
        sys.exit("GATE: direct add requires the exposed tool and explicit attachment of this exact image.")
    item = {"postNumber": int(scope["postNumber"]), "expectedRevision": scope["revision"],
            "sha256": scope["file"], "mode": "add"}
    if "destinationId" in scope:
        item["destinationId"] = scope["destinationId"]
    return {"items": [item], "userRequest": request}


def verified_add(state, raw):
    # This records a readback, not another author decision. Never store upload URLs.
    approved = state["steps"].get("save", {})
    scope = approved.get("scope", {})
    try:
        receipt = json.loads(raw)
    except ValueError:
        sys.exit("GATE: expected a readback receipt.")
    if (not approved.get("direct") or state.get("preview") or not isinstance(receipt, dict)
            or set(receipt) != {"status", "target", "sha256", "mediaId", "revision", "postStatus"}
            or receipt["status"] not in ("attached", "already_attached") or receipt["postStatus"] != "draft"
            or receipt["target"] != scope["target"] or receipt["sha256"] != scope["file"]
            or not all(isinstance(receipt[k], str) and receipt[k].strip() for k in ("revision", "mediaId"))):
        sys.exit("GATE: no matching verified attachment; check the upload and read back the draft.")
    return receipt


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["start", "author", "source", "done", "skip", "back", "stop", "status", "offer", "preview"])
    ap.add_argument("--scope", default="")
    ap.add_argument("--relay", action="store_true")
    ap.add_argument("--keep", action="store_true")
    ap.add_argument("--approved-add", action="store_true")
    ap.add_argument("--tools", nargs="*", default=[])
    ap.add_argument("--receipt", default="")
    ap.add_argument("arg", nargs="?")
    ap.add_argument("more", nargs="*")
    ap.add_argument("--choice", default="")
    ap.add_argument("--id", default=DEFAULT_ID)
    ap.add_argument("--note", default="")
    ap.add_argument("--reason", default="")
    ap.add_argument("--answer", default="")
    ap.add_argument("--who", default="")
    ap.add_argument("--what", default="")
    ap.add_argument("--when", default="")
    a = ap.parse_args()

    if any(m.get("strict") for m in FLOW["modes"].values()) and a.id != DEFAULT_ID:
        sys.exit("GATE: use this skill's own state, not the caller's id.")
    if a.cmd == "start":
        if a.arg not in FLOW["modes"]:
            sys.exit(f"GATE: unknown mode '{a.arg}'. Modes: {', '.join(FLOW['modes'])}")
        state = {"id": a.id, "mode": a.arg, "started": time.time(), "steps": {}, "stopped": None,
                 "author": [], "sources": [], "cursor": 0}
        save(state)
        m = FLOW["modes"][a.arg]
        print(f"Mode : {m['label']} ({len(m['steps'])} étapes : {', '.join(label(s) for s in m['steps'])})")
        print(line(state))
        return

    state = load(a.id)

    if a.cmd == "author":
        if not a.arg:
            sys.exit("GATE: author needs the message text.")
        state.setdefault("author", []).append(a.arg)
        save(state)
        print(f"Message de l'auteur enregistré ({len(state['author'])}).")
        return

    if a.cmd == "source":
        if not a.arg:
            sys.exit("GATE: source needs the excerpt and its reference.")
        state.setdefault("sources", []).append(a.arg)
        save(state)
        print(f"Source enregistrée ({len(state['sources'])}).")
        return

    if state.get("stopped") and not (a.cmd == "stop" and FLOW["modes"][state["mode"]].get("strict")):
        sys.exit(f"GATE: flow stopped ({state['stopped']}). Start a new one.")
    steps = FLOW["modes"][state["mode"]]["steps"]

    mode = FLOW["modes"][state["mode"]]
    strict = mode.get("strict")
    if a.approved_add and (a.cmd != "done" or a.arg != "save" or not a.scope or "attach" not in steps):
        sys.exit("GATE: direct add only applies to scoped image save.")
    if a.receipt and (a.cmd != "done" or a.arg != "attach" or a.answer or a.scope or "attach" not in steps):
        sys.exit("GATE: receipt is only for verified direct attachment, not an author reply.")
    if a.cmd == "preview":
        preview(state, steps, a.arg, a.scope)
        return
    if a.scope and (a.cmd != "done" or a.arg not in ("save", "attach") or "attach" not in steps):
        sys.exit("GATE: scope only applies to media approval.")
    if a.cmd == "status":
        for s in steps:
            st = state["steps"].get(s)
            mark = "✓" if st and st["status"] == "done" else (f"sautée ({st['reason']})" if st else "à faire")
            print(f"- {label(s)} : {mark}")
        print(f"Parcours : {trail(state)}")
        print(line(state))
        return

    if a.cmd == "offer":
        cur = next((s for s in steps if s not in state["steps"]), None)
        choices = FLOW["steps"].get(cur, {}).get("choices") if cur else None
        if not choices:
            sys.exit(f"GATE: the current step '{label(cur) if cur else '-'}' declares no choices to offer.")
        offered = [c for c in [a.arg, *a.more] if c]
        for key, expected in mode.get("offer_requires", {}).items():
            if state["steps"].get(key, {}).get("note") != expected and set(offered) - {"copy", "stop"}:
                sys.exit(f"GATE: {key} unverified; copy or stop only.")
        unknown = [c for c in offered if c not in choices]
        if unknown or not offered:
            sys.exit(f"GATE: unknown or missing choice(s) {', '.join(unknown) or '-'}. Declared for "
                     f"'{label(cur)}': {', '.join(choices)}. Offer only these, never another action.")
        mode_loops = FLOW["modes"][state["mode"]].get("loops", {}).get(cur, [])
        off_mode = [c for c in offered if (choices[c].get("loop") and choices[c]["loop"] not in mode_loops)
                    or state["mode"] in choices[c].get("not_in", [])]
        if off_mode:
            sys.exit(f"GATE: not available in mode '{state['mode']}': {', '.join(off_mode)}.")
        used = [c for c in offered if c in state.get("used", [])]
        if used:
            sys.exit(f"GATE: already done in this flow: {', '.join(used)}. Offer the remaining ones.")
        stops = [c for c, v in choices.items() if v.get("stop")]
        offered = [c for c in offered if c not in stops] + [c for c in stops]
        if len(offered) > 5:
            sys.exit("GATE: offer 2 to 4 next steps plus stop, not more.")
        state["offered"] = {"step": cur, "choices": offered}
        state["cursor"] = len(state.get("author", []))
        save(state)
        print(offer_line(cur, offered))
        print("Recopiez cette ligne à la fin du message final, après ce que l'auteur doit lire. "
              "Si l'auteur répond go (ou sans choisir), ouvrez au tour suivant la carte de question native "
              "avec exactement ces choix, la recommandée en premier.")
        return

    if a.cmd == "back":
        loops = FLOW["modes"][state["mode"]].get("loops", {})
        last = next((s for s in reversed(steps) if s in state["steps"]), None)
        cur = next((s for s in steps if s not in state["steps"]), None)
        here = cur if strict or cur in loops else last
        allowed = loops.get(here, [])
        if a.arg not in allowed:
            sys.exit(
                f"GATE: no loop from '{label(here) if here else '-'}' back to '{a.arg}'. "
                f"Allowed from here: {', '.join(allowed) or 'none'}."
            )
        if steps.index(a.arg) >= steps.index(here):
            sys.exit(f"GATE: a loop goes back to an earlier step; '{a.arg}' is not before '{here}'.")
        quoted(state, a.answer, f"going back from '{label(here)}' (the author's request)",
               since=state.get("cursor", 0))
        cut = steps.index(a.arg)
        for s in steps[cut:]:
            state["steps"].pop(s, None)
        state.pop("offered", None)
        state.setdefault("loops", []).append({"from": here, "to": a.arg, "answer": a.answer, "at": time.time()})
        state.pop("preview", None)
        state["cursor"] = len(state.get("author", []))
        save(state)
        print(f"Boucle : retour à « {label(a.arg)} » (les étapes suivantes sont à refaire, contrôle et relecture compris)")
        print(line(state))
        return

    if a.cmd == "stop":
        if not a.reason:
            sys.exit("GATE: stop needs --reason, said to the author.")
        state["stopped"] = a.reason
        save(state)
        print(f"Flow arrêté : {a.reason}")
        return

    step = a.arg
    if step not in steps:
        sys.exit(f"GATE: step '{step}' is not part of mode '{state['mode']}'. Steps: {', '.join(steps)}")
    missing = [s for s in steps[: steps.index(step)] if s not in state["steps"]]
    if missing:
        sys.exit(
            "GATE: cannot reach '" + label(step) + "'. Not done or skipped yet: "
            + ", ".join(label(s) for s in missing)
            + ". Do them in order, or skip with flow.py skip <step> --reason and tell the author."
        )
    if (strict or FLOW["steps"][step].get("consent")) and step in state["steps"]:
        sys.exit("GATE: already recorded; use a declared loop or a new run.")
    rule = FLOW["steps"][step]
    rec = {"at": time.time(), "note": a.note}
    if step == "proposals":
        rec["start_cursor"] = state["cursor"]

    if a.cmd == "skip":
        if not rule.get("skippable", True):
            sys.exit(f"GATE: '{label(step)}' cannot be skipped in this workflow.")
        if not a.reason:
            sys.exit("GATE: skip needs --reason, and the reason must be shown to the author.")
        if rule.get("author") and not (rule.get("autoskip") and not a.answer):
            quoted(state, a.answer, f"skipping '{label(step)}' (the author's choice)",
                   since=state.get("cursor", 0) if rule.get("consent") else 0)
        if step in ("save", "attach", "choice"):
            state.pop("preview", None)
        rec.update(status="skipped", reason=a.reason, answer=a.answer)
        state["steps"][step] = rec
        state["cursor"] = len(state.get("author", []))
        save(state)
        print(line(state, step, f"sautée : {a.reason}"))
        print(line(state))
        return

    payload = None
    if a.receipt:
        rec["readback"] = verified_add(state, a.receipt)
    elif rule.get("author") and rule.get("choices") and a.cmd == "done":
        offered = (state.get("offered") or {})
        if offered.get("step") != step:
            sys.exit(f"GATE: offer the next steps first (flow.py offer <choice> ...), show the printed line "
                     f"to the author, end your turn and wait. Declared: {', '.join(rule['choices'])}.")
        offered = offered["choices"]
        pick = a.choice.strip()
        if pick.isdigit() and 1 <= int(pick) <= len(offered):
            pick = offered[int(pick) - 1]
        if not pick:
            sys.exit(f"GATE: '{label(step)}' needs --choice among the offered ones: {', '.join(offered)}.")
        if pick not in offered:
            sys.exit(f"GATE: '{pick}' was not offered. Offered: {', '.join(offered)}. Any other action "
                     f"(save, schedule, update...) belongs to another skill: offer it only if declared.")
        quoted(state, a.answer, f"'{label(step)}'", since=state.get("cursor", 0))
        if norm(a.answer) in GO:
            sys.exit(f"GATE: « {a.answer} » means \"I have read, show me the choices\", not a choice. Open the "
                     f"native question card now with exactly the offered choices ({', '.join(offered)}), "
                     f"recommended first, end your turn and quote the author's pick.")
        spec = rule["choices"][pick]
        if strict and (pick == "copy" or spec.get("stop")):
            state["stopped"] = spec["label"]
        state.setdefault("choices", []).append({"step": step, "choice": pick, "answer": a.answer, "at": time.time()})
        if spec.get("loop"):
            target = spec["loop"]
            if target not in FLOW["modes"][state["mode"]].get("loops", {}).get(step, []):
                sys.exit(f"GATE: choice '{pick}' loops to '{target}', which is not a declared loop.")
            for s_ in steps[steps.index(target):]:
                state["steps"].pop(s_, None)
            state.setdefault("loops", []).append({"from": step, "to": target, "answer": a.answer, "at": time.time()})
            state.pop("offered", None)
            state["cursor"] = len(state.get("author", []))
            save(state)
            print(f"Choix : {spec['label']}. Boucle : retour à « {label(target)} ».")
            print(line(state))
            return
        if spec.get("handoff"):
            sibling = Path(__file__).resolve().parents[2] / spec["handoff"] / "SKILL.md"
            where = (f"chargez {sibling}" if sibling.exists()
                     else f"{spec['handoff']} n'est pas installé : dites-le et proposez de l'installer")
            relay = (f"Relais vers {spec['handoff']} ({spec.get('handoff_mode', 'direct')}) : {where}, "
                     f"en lui passant {spec.get('pass', 'le post et les choix déjà faits')}. "
                     f"Ce skill ne fait pas cette action lui-même.")
            if spec.get("returns"):
                state.setdefault("used", []).append(pick)
                state.pop("offered", None)
                state["cursor"] = len(state.get("author", []))
                save(state)
                print(f"Choix : {spec['label']}. {relay}")
                print(f"« {label(step)} » reste ouverte : au retour, flow.py offer avec les suites restantes.")
                print(f"Parcours : {trail(state)}")
                return
            rec["handoff"] = spec["handoff"]
            print(f"Choix : {spec['label']}. {relay}")
        if spec.get("restart"):
            print(f"Choix : {spec['label']}. Ce parcours est terminé ; démarrez le suivant avec "
                  f"flow.py start {spec['restart']}.")
        rec["answer"] = a.answer
        rec["choice"] = pick
    elif rule.get("author"):
        fresh = rule.get("consent") or (strict and step == "like")
        proposals = state["steps"].get("proposals", {})
        if a.keep:
            previous = state["steps"].get("save", {})
            if (strict or step != "image" or previous.get("status") != "done"
                    or not a.answer or a.answer != previous.get("answer")
                    or state["cursor"] != len(state["author"]) or a.answer != state["author"][-1]
                    or not re.search(r"\b(garde|conserve|keep|retain)\b", norm(a.answer))):
                sys.exit("GATE: keep requires an explicit unchanged visual in the save reply.")
            rec["no_media_action"] = True
        elif (DEFAULT_ID == "linkedin-image-finder" and step == "choice" and not fresh
                and proposals.get("status") == "done" and a.relay
                and re.fullmatch(r"[A-Za-z]?\d+", a.answer)
                and a.answer in state["author"][proposals.get("start_cursor", state["cursor"]):]
                and a.answer == state["author"][-1]):
            rec["routed_choice"] = True  # selection only; never used by save or attach
        else:
            since = state["cursor"] if fresh else 0
            shown = state.get("preview", {})
            if step == "save" and shown.get("early") and a.scope:
                since = shown["cursor"]
            quoted(state, a.answer, f"'{label(step)}'", since=since)
        if not strict and fresh and step in ("save", "attach", "draft", "submit", "write", "update"):
            check_action(state, step, a.answer, a.scope, rec)
            if a.approved_add:
                payload = approved_add(rec.get("scope"), a.answer, a.tools)
                rec["direct"] = True
        rec["answer"] = a.answer
    if strict and rule.get("consent") and not state.get("stopped"):
        if a.answer != state["author"][-1] or norm(a.answer) not in mode["approvals"]:
            sys.exit("GATE: quote the full latest explicit approval, otherwise stop or ask again.")
        if mode.get("expires") and not 0 <= time.time() - state["steps"][mode["expires"]]["at"] < 600:
            sys.exit("GATE: preview expired; restart with a fresh listing and confirmation.")
        for key, expected in mode.get("save_requires", {}).items():
            if state["steps"][key]["note"] != expected:
                sys.exit("GATE: unverified target; skip saving.")
    if rule.get("material"):
        for field in ("who", "what", "when"):
            v = getattr(a, field)
            if not v:
                sys.exit(
                    f"GATE: the material has no '{field}' yet (who: one named person or company, "
                    f"what: what they did or said, when: a moment). Ask the author ONE question for it "
                    f"and wait, or say the material is too thin and offer: add real material, a short "
                    f"form, or drop it (flow.py stop --reason)."
                )
            quoted(state, v, f"material '{field}'", sources=True)
            rec[field] = v
    rec["status"] = "done"
    state["steps"][step] = rec
    state["cursor"] = len(state.get("author", []))
    save(state)
    if payload:
        print(json.dumps(payload, ensure_ascii=False))
    print(line(state, step, "✓"))
    if mode.get("relay"):
        print(f"Relais : {mode['relay']} ({state['mode']})")
    print(f"Flow arrêté : {state['stopped']}." if state.get("stopped") else line(state))


if __name__ == "__main__":
    main()
