#!/usr/bin/env python3
"""Mechanical checks on a LinkedIn post before it is shown to the author.

Reads the post from a file argument or stdin. Exit 0 when clean, 1 with one
finding per line otherwise. It checks form only; facts and invented memories
are the reviewer's job (references/reviewer.md).

Usage: check_post.py [file] [--lang fr|en]
"""
import re
import sys

CONJ = r"(et|ou|ni|mais|donc|or|car)"
MAX_LINE = 160        # the author's lines: median about 40 characters, rarely above 160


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
        if re.search(r"#\w", l):
            out.append(f"ligne {n} : hashtag")
        if not re.search(r"https?://", l):
            k = sentences(l) + 1
            if k >= 3 and len(l.strip()) > 80:
                out.append(f"mise en forme, ligne {n} : {k} phrases sur une même ligne, passer à la ligne après chaque phrase (deux phrases courtes liées au plus) : « {l.strip()[:80]} »")
            elif len(l.strip()) > MAX_LINE:
                out.append(f"mise en forme, ligne {n} : ligne de {len(l.strip())} caractères, la couper : « {l.strip()[:80]} »")
    if re.search(r"(lien|link)[^\n]{0,20}(en |in the )?comment", text, re.I) and re.search(r"https?://", text):
        out.append("lien annoncé en commentaire mais une URL est dans le post")
    if not text.strip():
        out.append("texte vide")
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    lang = "en" if "--lang" in sys.argv and sys.argv[sys.argv.index("--lang") + 1] == "en" else "fr"
    text = open(args[0], encoding="utf-8").read() if args else sys.stdin.read()
    findings = check(text, lang)
    if findings:
        print("\n".join(findings))
        sys.exit(1)
    print("OK : aucun défaut mécanique")


if __name__ == "__main__":
    main()
