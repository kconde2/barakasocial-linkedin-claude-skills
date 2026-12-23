#!/usr/bin/env python3
"""Mechanical checks on a LinkedIn post before it is shown to the author.

Reads the post from a file argument or stdin. Exit 0 when clean, 1 with one
finding per line otherwise. It checks form only (typography, layout, and in
French the narration tense: plus-que-parfait or passé simple for the action, and
a story told in the imparfait);
facts and invented memories are the reviewer's job (references/reviewer.md).

With --hook (LinkedIn posts only, not comments or profiles) it also prints what
is likely visible before "see more" and flags an opening block that does not fit.

Usage: check_post.py [file] [--lang fr|en] [--hook]
"""
import re
import sys
import textwrap

CONJ = r"(et|ou|ni|mais|donc|or|car)"
MAX_LINE = 160        # default: a line this long reads as a dense block on a phone

# What shows before "see more" on LinkedIn. LinkedIn publishes no threshold for organic
# posts: these are working estimates, not official limits. Blank lines take a line.
HOOK_LINES = 3
PHONE_WIDTH = 45
DESKTOP_WIDTH = 70


# Tenses (French). The action is told in the passé composé or the narrative present,
# never in the plus-que-parfait or the passé simple. The imparfait stays free for
# setting and habits, possession (« j'avais 3 clients ») and « c'était » are not flagged.
PQP_AUX = r"(?:avais|avait|avions|aviez|avaient)"
PQP_ADVERBS = (r"(?:déjà|toujours|bien|enfin|aussi|même|tout|encore|souvent|beaucoup|longtemps|"
               r"vraiment|pourtant|seulement|trop|vite|presque|juste)")
PARTICIPLE = re.compile(r"^[a-zàâçéèêëîïôûùüœ]+(?:é|és|i|is|u|us|it|its|ert|erts|int|ints)$")
NOT_PARTICIPLE = {
    "plus", "peu", "du", "aussi", "ici", "tout", "trois", "depuis", "puis", "lui", "qui", "parmi",
    "ni", "mais", "jamais", "si", "ainsi", "tort", "droit", "beau", "lieu", "parfois", "autrefois",
    "souci", "avis", "huit", "nuit", "petit", "bruit", "crédit", "profit", "esprit", "début",
    "but", "statut", "salut", "institut", "défaut", "fois", "mois", "pis", "ami", "amis",
}
PQP = re.compile(rf"\b{PQP_AUX}\s+(?:{PQP_ADVERBS}\s+)?([a-zàâçéèêëîïôûùüœ]+)\b")
# passé simple: irregular forms that are never present tense, after a subject pronoun
PS_IRREGULAR = (
    "fut furent eut eurent fit firent prit prirent mit mirent vint vinrent tint tinrent dut durent "
    "put purent sut surent dirent répondit répondirent partit partirent sortit sortirent perdit "
    "perdirent vendit vendirent attendit attendirent entendit entendirent rendit rendirent descendit "
    "ouvrit ouvrirent offrit offrirent découvrit découvrirent comprit comprirent apprit apprirent "
    "reprit reprirent devint devinrent revint revinrent obtint obtinrent voulut voulurent reçut "
    "reçurent connut connurent parut parurent apparut mourut naquit vécut crut conclut "
    "fus fis pris mis vins eus dus pus sus fûmes fûtes"
).split()
PS_PRONOUN = r"(?:j'|(?:je|tu|il|elle|on|nous|vous|ils|elles)\s+)"
PS_IRREGULAR_RE = re.compile(rf"(?:^|[\s«\"(])({PS_PRONOUN})({'|'.join(PS_IRREGULAR)})\b", re.I)
# first-group passé simple: « il demanda », « je demandai », « nous demandâmes »
PS_FIRST_A = re.compile(r"(?:^|[\s«\"(])(il|elle|on)\s+([a-zàâçéèêëîïôûùüœ]{3,}a)\b", re.I)
PS_FIRST_AI = re.compile(r"(?:^|[\s«\"(])(je\s+|j')([a-zàâçéèêëîïôûùüœ]{2,}ai)\b", re.I)
PS_FIRST_PLURAL = re.compile(r"(?:^|[\s«\"(])(nous|vous)\s+([a-zàâçéèêëîïôûùüœ]{2,}(?:âmes|âtes|îmes|îtes))\b", re.I)
PS_ERENT = re.compile(r"\b([a-zàâçéèêëîïôûùüœ]{3,}èrent)\b")
# present tense of -érer verbs also ends in -èrent: never flag them
ERER_PRESENT = set(
    "espèrent désespèrent gèrent digèrent suggèrent exagèrent ingèrent préfèrent considèrent opèrent "
    "coopèrent génèrent régénèrent accélèrent tolèrent récupèrent réitèrent exaspèrent libèrent "
    "modèrent délibèrent insèrent réfèrent diffèrent transfèrent confèrent interfèrent persévèrent "
    "prospèrent altèrent infèrent vénèrent énumèrent tempèrent lacèrent ulcèrent pèrent sèrent "
    "réverbèrent légifèrent prolifèrent vocifèrent".split()
)
NOT_PS_A = {"va", "a", "la", "ça", "déjà", "voilà", "cela", "là", "sa", "ma", "ta"}

# A story told in the imparfait: the imparfait is for the setting and habits, so one or
# two verbs pass; from IMPARFAIT_MAX distinct verbs the actions are told in it. Être and
# avoir (setting, possession) and the conditional (-rait) are never counted.
IMPARFAIT_MAX = 3
IMPARFAIT_RE = re.compile(r"\b([a-zàâçéèêëîïôûùüœ]{2,}(?:ait|aient))\b", re.I)
NOT_IMPARFAIT = set(
    "était étaient avait avaient fait parfait imparfait satisfait insatisfait trait lait souhait attrait "
    "portrait extrait retrait abstrait distrait bienfait méfait forfait refait défait contrefait "
    "plait déplait surfait stait".split()
)


def imparfait_findings(text):
    narration = re.sub(r"«[^»]*»|\"[^\"]*\"|“[^”]*”", " ", text)
    verbs = []
    for m in IMPARFAIT_RE.finditer(narration):
        w = m.group(1).lower()
        if w in NOT_IMPARFAIT or w.endswith(("rait", "raient")) or w in verbs:
            continue
        verbs.append(w)
    if len(verbs) < IMPARFAIT_MAX:
        return []
    return [f"temps : {len(verbs)} verbes à l'imparfait ({', '.join(verbs[:5])}), raconter les actions au "
            "présent de narration ou au passé composé ; l'imparfait seulement pour le décor et les habitudes"]


def tense_findings(n, l):
    out = []
    # exact quotations keep their own tenses: check only the narration outside « » and " "
    l = re.sub(r"«[^»]*»|\"[^\"]*\"|“[^”]*”", " ", l)
    for m in PQP.finditer(l):
        word = m.group(1)
        before = l[max(0, m.start() - 14):m.start()]
        if re.search(r"\bn['’]\s*$|\bne\s+$", before, re.I):
            continue  # negated background state: « le devis n'avait pas bougé »
        if re.search(r"\bs(?:i\s|['’])", before, re.I):
            continue  # hypothesis: « si j'avais su »
        if word in NOT_PARTICIPLE or not PARTICIPLE.match(word):
            continue
        out.append(f"temps, ligne {n} : plus-que-parfait « {m.group(0).strip()} », raconter l'action au passé composé ou au présent de narration")
    found = [m.group(0).strip(" «\"(") for m in PS_IRREGULAR_RE.finditer(l)]
    found += [m.group(0).strip(" «\"(") for m in PS_FIRST_A.finditer(l)
              if m.group(2).lower() not in NOT_PS_A and not m.group(2).lower().endswith("ra")]
    found += [m.group(0).strip(" «\"(") for m in PS_FIRST_AI.finditer(l)
              if not m.group(2).lower().endswith(("rai", "ais"))]
    found += [m.group(0).strip(" «\"(") for m in PS_FIRST_PLURAL.finditer(l)]
    found += [m.group(1) for m in PS_ERENT.finditer(l) if m.group(1).lower() not in ERER_PRESENT]
    for f in found:
        out.append(f"temps, ligne {n} : passé simple « {f} », raconter l'action au passé composé ou au présent de narration")
    return out


def sentences(line):
    # count sentence ends inside a line, ignoring decimals, initials and ellipses at the end
    return len(re.findall(r"[a-zà-ÿ0-9)»\"'][.!?](?=\s+[A-ZÀ-ÖØ-Þ«\"])", line))


def check(text, lang="fr"):
    out = []
    for n, l in enumerate(text.splitlines(), 1):
        if "\u2014" in l:
            out.append(f"ligne {n} : tiret cadratin (—) interdit : « {l.strip()[:80]} »")
        if lang == "fr":
            for m in re.finditer(rf",\s+{CONJ}\b", l):
                out.append(f"ligne {n} : virgule avant « {m.group(1)} » : « {l.strip()[:80]} »")
            if "\u2019" in l:
                out.append(f"ligne {n} : apostrophe courbe (’), utiliser l'apostrophe droite")
            out.extend(tense_findings(n, l))
        if re.search(r"#\w", l):
            out.append(f"ligne {n} : hashtag")
        if not re.search(r"https?://", l):
            k = sentences(l) + 1
            if k >= 3 and len(l.strip()) > 80:
                out.append(f"mise en forme, ligne {n} : {k} phrases sur une même ligne, passer à la ligne après chaque phrase (deux phrases courtes liées au plus) : « {l.strip()[:80]} »")
            elif len(l.strip()) > MAX_LINE:
                out.append(f"mise en forme, ligne {n} : ligne de {len(l.strip())} caractères, la couper : « {l.strip()[:80]} »")
    if lang == "fr":
        out.extend(imparfait_findings(text))
    if re.search(r"(lien|link)[^\n]{0,20}(en |in the )?comment", text, re.I) and re.search(r"https?://", text):
        out.append("lien annoncé en commentaire mais une URL est dans le post")
    if not text.strip():
        out.append("texte vide")
    return out


def visual_lines(text, width):
    """The lines a reader sees once the text wraps; a blank line counts as one."""
    out = []
    for l in text.strip().splitlines():
        out.extend(textwrap.wrap(l.strip(), width, break_on_hyphens=False) or [""])
    return out


def visible_hook(text, width):
    lines = visual_lines(text, width)[:HOOK_LINES]
    while lines and not lines[-1]:
        lines.pop()
    return lines


def hook_findings(text):
    block = re.split(r"\n[ \t]*\n", text.strip(), maxsplit=1)[0]
    n = len(visual_lines(block, PHONE_WIDTH))
    if n <= HOOK_LINES:
        return []
    return [f"accroche : le premier bloc prend environ {n} lignes sur téléphone, {HOOK_LINES} visibles avant "
            "« voir plus » (estimation) ; le resserrer ou mettre une ligne vide après l'essentiel"]


def hook_preview(text):
    out = []
    for name, width in (("téléphone", PHONE_WIDTH), ("ordinateur", DESKTOP_WIDTH)):
        out.append(f"visible avant « voir plus », {name} (estimation) : " + " / ".join(l or "(ligne vide)" for l in visible_hook(text, width)))
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    lang = "en" if "--lang" in sys.argv and sys.argv[sys.argv.index("--lang") + 1] == "en" else "fr"
    text = open(args[0], encoding="utf-8").read() if args else sys.stdin.read()
    findings = check(text, lang)
    if "--hook" in sys.argv and text.strip():
        findings += hook_findings(text)
        print("\n".join(hook_preview(text)))
    if findings:
        print("\n".join(findings))
        sys.exit(1)
    print("OK : aucun défaut mécanique")


if __name__ == "__main__":
    main()
