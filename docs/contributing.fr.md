# Tester et contribuer

[Accueil](../README.fr.md) · [English](contributing.md)

Les [cas de recette](../tests/manual-cases.md) servent à tester une sortie réelle dans Claude. Ils couvrent les sujets concrets, les informations manquantes, les chiffres inventés, la langue et les demandes hors périmètre. La version initiale n'a pas encore été évaluée dans le compte Claude de l'utilisateur.

Les [cas de recette du writer](../tests/writer-manual-cases.md) couvrent le format, la coopération facultative avec les accroches, la matière manquante et la fidélité aux faits. Ces scénarios manuels ne prouvent pas automatiquement la qualité des textes.

Les [cas de recette de l'analyse](../tests/analyzer-manual-cases.md) couvrent l'accès MCP, l'aperçu ou la conservation du diagnostic, la version du texte et la provenance réelle des relectures. Les [cas de personnalisation](../tests/personalization-manual-cases.md) couvrent les questions interactives, la portée des préférences et la persistance effective. Un [essai comportemental isolé de 3 cas](../tests/behavior-smoke-results.md) a vérifié l'absence de MCP, une sauvegarde de profil et une préférence temporaire. Le reste de la recette et l'intégration MCP dans les clients restent à vérifier.

Les fichiers restent simples :

```text
skills/<skill>/SKILL.md                   Instructions installables (10 skills)
skills/*/references/process.md           Carte du processus et règles d'interaction, identique dans chaque skill
skills/*/references/personalization.md   Personnalisation commune
skills/*/references/profile-schema.md    Schéma du profil privé partagé
skills/linkedin-image-*/references/panels.md   Découpages en cases communs aux skills d'image
docs/processus/                          Schémas du processus et atlas (scripts/build_process_atlas.py)
tests/test_*.py                          Vérifications automatiques (packaging, copies partagées, processus)
tests/*manual-cases.md                   Scénarios de recette manuelle
scripts/package_skill.py                 Fabrication des ZIP
```

Pour vérifier le packaging et reconstruire le ZIP avec Python 3 :

```sh
python3 -m unittest discover -s tests -p 'test_*.py'
python3 scripts/package_skill.py linkedin-topic-finder
python3 scripts/package_skill.py linkedin-hook-generator
python3 scripts/package_skill.py linkedin-post-writer
python3 scripts/package_skill.py linkedin-takeaway-line
python3 scripts/package_skill.py linkedin-post-analyzer
python3 scripts/package_skill.py linkedin-profile-optimizer
python3 scripts/package_skill.py linkedin-performance-review
python3 scripts/package_skill.py linkedin-image-finder
python3 scripts/package_skill.py linkedin-image-meme
python3 scripts/package_skill.py linkedin-image-infographic
```

Le dossier `dist/` est généré et ignoré par Git. Chaque ZIP est construit à partir des fichiers du skill, sans configuration locale ni données utilisateur.

Les [cas de l'optimiseur de profil](../tests/profile-optimizer-manual-cases.md) couvrent la matière fournie, le MCP facultatif, les versions anciennes ou locales, les images non consultées et l'absence d'écriture. Ces scénarios restent à exécuter dans le client cible.

Les [cas du Topic Finder](../tests/topic-finder-manual-cases.md) couvrent les réactions, les campagnes, la transmission au writer et les préférences. Voir les [résultats des essais preview.10](../tests/topic-finder-smoke-results.md) pour distinguer les cas exécutés de ceux qui restent à tester.

## Règles d'interaction des skills

Tous les skills suivent les mêmes règles d'interaction, écrites dans [AGENTS.md](../AGENTS.md) et dans le `references/process.md` de chaque skill :

- **Outil de question natif du client** : `AskUserQuestion` dans Claude Code, `request_user_input_async` ou `request_user_input` dans Codex (quand le mode le permet), `clarify` dans Hermes, sinon l'outil de choix du client ou des options numérotées dans le chat.
- **Un bloc de question par décision** : plusieurs décisions indépendantes vont dans un seul appel, jamais fusionnées en options combinées.
- **Options visuelles en tableau dans le chat** avant de demander : miniature ou maquette, texte exact de chaque case, case de la chute.
- **Étape suivante à la fin de chaque exécution** : 2 à 4 étapes du processus partagé, la recommandée en premier, plus « arrêter ici ».
- **Modifier ou ajouter un skill** : mettre à jour `references/process.md` dans un dossier de skill, le copier dans tous les autres (les tests vérifient que les copies sont identiques), mettre à jour les schémas de `docs/processus/`, régénérer l'atlas avec `python3 scripts/build_process_atlas.py` et mettre à jour les deux README.