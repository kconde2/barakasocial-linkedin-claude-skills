# Tester et contribuer

[Accueil](../README.fr.md) · [English](contributing.md)

Les [cas de recette](../tests/manual-cases.md) servent à tester une sortie réelle dans Claude. Ils couvrent les sujets concrets, les informations manquantes, les chiffres inventés, la langue et les demandes hors périmètre. La version initiale n'a pas encore été évaluée dans le compte Claude de l'utilisateur.

Les [cas de recette du writer](../tests/writer-manual-cases.md) couvrent le format, la coopération facultative avec les accroches, la matière manquante et la fidélité aux faits. Ces scénarios manuels ne prouvent pas automatiquement la qualité des textes.

Les [cas de recette de l'analyse](../tests/analyzer-manual-cases.md) couvrent l'accès MCP, l'aperçu ou la conservation du diagnostic, la version du texte et la provenance réelle des relectures. Les [cas de personnalisation](../tests/personalization-manual-cases.md) couvrent les questions interactives, la portée des préférences et la persistance effective. Un [essai comportemental isolé de 3 cas](../tests/behavior-smoke-results.md) a vérifié l'absence de MCP, une sauvegarde de profil et une préférence temporaire. Le reste de la recette et l'intégration MCP dans les clients restent à vérifier.

Les fichiers restent simples :

```text
skills/<skill>/SKILL.md                   Instructions installables (22 skills)
skills/*/references/process.md           Carte du processus et règles d'interaction, identique dans chaque skill
skills/*/references/personalization.md   Personnalisation commune
skills/*/references/profile-schema.md    Schéma du profil privé partagé : sections, objectifs et sections exigées, avancement de l'onboarding (identique dans les 12 skills qui lisent le profil)
skills/linkedin-image-*/references/panels.md   Découpages en cases, copie identique dans les skills d'image qui utilisent le catalogue de cases
skills/*/scripts/flow.json               Workflow verrouillé d'un skill : étapes, modes, boucles (21 skills)
skills/*/scripts/flow.py                 Garde-fou du workflow, identique octet pour octet dans chaque skill verrouillé
skills/*/scripts/check_post.py           Contrôles mécaniques d'un post (typographie, mise en forme, temps du récit en français), identique dans les 8 skills qui écrivent du texte (avec references/reviewer.md)
docs/processus/                          Schémas du processus et atlas (scripts/build_process_atlas.py)
docs/processus/flows/                    Carte du système et diagrammes d'états des skills, générés (scripts/build_flow_diagrams.py, qui écrit aussi skills/*/references/flow-map.md)
tests/test_*.py                          Vérifications automatiques (packaging, copies partagées, processus, moteur de flow, diagrammes)
evals/                                   Evals de comportement avec Claude Code (hors unittest, voir evals/README.md)
tests/*manual-cases.md                   Scénarios de recette manuelle
scripts/package_skill.py                 Fabrication des ZIP
scripts/release.py                       Publication d'une version en une commande (sur demande explicite de Kaba)
public-skills.json                       Version publiée de chaque skill, lue par les pages publiques de l'application
```

Pour vérifier le packaging et reconstruire le ZIP avec Python 3 :

Pour exécuter les tests des moteurs Visages humains et Montage légendé, utilise Python 3.9+ avec Pillow. Vérifie les deux modes avec des images de test : aucune association sans deux accords distincts, aucun historique sans relecture. Ne place jamais de manifeste, photo, preuve ou historique dans les dossiers des skills.

```sh
python3 -m unittest discover -s tests -p 'test_*.py'
python3 scripts/package_skill.py linkedin-topic-finder
python3 scripts/package_skill.py linkedin-angle-finder
python3 scripts/package_skill.py linkedin-hook-generator
python3 scripts/package_skill.py linkedin-post-writer
python3 scripts/package_skill.py linkedin-post-writer-sales
python3 scripts/package_skill.py linkedin-post-writer-from-image
python3 scripts/package_skill.py linkedin-comment-writer
python3 scripts/package_skill.py linkedin-takeaway-line
python3 scripts/package_skill.py linkedin-post-analyzer
python3 scripts/package_skill.py linkedin-post-compare-top
python3 scripts/package_skill.py linkedin-profile-optimizer
python3 scripts/package_skill.py linkedin-performance-review
python3 scripts/package_skill.py linkedin-image-finder
python3 scripts/package_skill.py linkedin-image-meme
python3 scripts/package_skill.py linkedin-image-meme-programmerhumor
python3 scripts/package_skill.py linkedin-image-meme-imgflip
python3 scripts/package_skill.py linkedin-image-meme-human
python3 scripts/package_skill.py linkedin-image-meme-caption
python3 scripts/package_skill.py linkedin-image-photo
python3 scripts/package_skill.py linkedin-image-infographic
python3 scripts/package_skill.py linkedin-onboarding
```

Le dossier `dist/` est généré et ignoré par Git. Chaque ZIP est construit à partir des fichiers du skill, sans configuration locale ni données utilisateur.

Les [cas de l'optimiseur de profil](../tests/profile-optimizer-manual-cases.md) couvrent la matière fournie, le MCP facultatif, les versions anciennes ou locales, les images non consultées et l'absence d'écriture. Ces scénarios restent à exécuter dans le client cible.

Les [cas du Topic Finder](../tests/topic-finder-manual-cases.md) couvrent les réactions, les campagnes, la transmission au writer et les préférences. Voir les [résultats des essais preview.10](../tests/topic-finder-smoke-results.md) pour distinguer les cas exécutés de ceux qui restent à tester.

## Modifier un workflow verrouillé

Les étapes d'un skill verrouillé, leur ordre, celles qui reviennent à l'auteur (`author`), qui demandent un oui frais (`consent`), qui peuvent être sautées (`skippable`, `autoskip`) ou qui exigent une matière réelle (`material`), les boucles de chaque mode et les suites déclarées de sa dernière étape de l'auteur (`choices` : `handoff` vers un autre skill avec `handoff_mode` et `returns`, `loop` vers une étape antérieure ou `stop` ; proposées avec `flow.py offer`, choisies avec `flow.py done <étape> --choice`) sont dans son `scripts/flow.json`. `scripts/flow.py` est le même moteur dans chaque skill verrouillé : ne jamais modifier une seule copie.

1. Modifier `skills/<skill>/scripts/flow.json` (et la section `## Workflow lock` de son SKILL.md quand les modes, étapes ou boucles qu'elle cite changent). Une boucle revient vers une étape antérieure du même mode.
2. Régénérer les diagrammes puis l'atlas :

   ```sh
   python3 scripts/build_flow_diagrams.py
   python3 scripts/build_process_atlas.py
   ```

3. Lancer les tests. `tests/test_flow_diagrams.py` échoue quand un diagramme commité diffère de `flow.json`, quand un mode cite une étape non définie, quand une boucle va vers l'avant ou quand les copies de `flow.py` ou de `check_post.py` diffèrent. `tests/test_flow_engine.py` couvre le garde-fou lui-même.
4. Facultatif : lancer les [evals de comportement](../evals/README.md) avec Claude Code pour voir un vrai agent suivre le nouveau workflow.

## Règles d'interaction des skills

Image fournie ou licence compatible : aucun justificatif demandé. Les crédits et filigranes restent en place. Même si les droits sont inconnus, tu peux chercher, préparer, afficher et choisir un rendu normal sans justificatif. Avant le transfert, un avertissement en gras accompagne le visuel exact. Dans la même question, choisis de continuer malgré l'incertitude, de changer d'image ou d'annuler. L'association au brouillon BarakaSocial exige un accord distinct après l'aperçu reçu. Aucun envoi à LinkedIn. Un aperçu privé reste local. Si l'usage est interdit ou incompatible, le skill propose une alternative.

Tous les skills suivent les mêmes règles d'interaction, écrites dans [AGENTS.md](../AGENTS.md) et dans le `references/process.md` de chaque skill :

- **Outil de question natif du client** : `AskUserQuestion` dans Claude Code, `request_user_input_async` ou `request_user_input` dans Codex (quand le mode le permet), `clarify` dans Hermes, sinon l'outil de choix du client ou des options numérotées dans le chat.
- **Un bloc de question par décision** : plusieurs décisions indépendantes vont dans un seul appel, jamais fusionnées en options combinées.
- **Options visuelles en tableau dans le chat** avant de demander : miniature ou maquette, texte exact de chaque case, case de la chute.
- **Section de profil manquante, au fil de l'eau** : un skill qui a besoin d'une section manquante du profil partagé propose de la remplir sur place dans la conversation avec linkedin-onboarding (cette section seulement, 3 questions au plus, écrite après accord) puis reprend sa tâche là où elle s'était arrêtée. Sinon il continue sans et dit ce qui sera plus faible. L'onboarding complet n'est jamais un préalable.
- **Étape suivante à la fin de chaque exécution** : 2 à 4 étapes du processus partagé écrites à la fin du message final, la recommandée en premier, plus « arrêter ici ». Un numéro ou les mots de l'utilisateur valent choix ; « go » ouvre la carte de question native avec exactement ces étapes. Aucune action hors de cette liste.
- **Où en est le travail** : chaque ligne d'étape imprimée par `flow.py` porte le fil du mode (✓ fait, – sauté, ● en cours, ○ à venir), montré en tête de chaque réponse.
- **Modifier ou ajouter un skill** : mettre à jour `references/process.md` dans un dossier de skill, le copier dans tous les autres (les tests vérifient que les copies sont identiques), mettre à jour les schémas de `docs/processus/`, régénérer l'atlas avec `python3 scripts/build_process_atlas.py` et mettre à jour les deux README.
- **Nom des spécialistes** : le spécialiste d'un aiguilleur reprend le nom du parent suivi de sa spécialité. Image Finder confie à `linkedin-image-meme`, `linkedin-image-photo` et `linkedin-image-infographic` et Image Meme confie ses sources à `linkedin-image-meme-programmerhumor`, `linkedin-image-meme-imgflip`, `linkedin-image-meme-human` et `linkedin-image-meme-caption` ; Post Writer confie à `linkedin-post-writer-<spécialité>` (`linkedin-post-writer-sales` et `linkedin-post-writer-from-image` aujourd'hui, plus tard `-story`, `-opinion`, `-calcul`). L'aiguilleur garde une table de routage extensible, transmet la matière et tous les choix déjà faits, cherche d'abord le dossier frère `../<spécialiste>/SKILL.md` et, si le spécialiste manque, le dit et propose de l'installer.

## Distribution du script de mise à jour

Chaque skill embarque un script Python sans dépendance (`scripts/skill_updates.py`) et sa procédure dans `references/updates.md`. Il y a trois familles, chacune avec son catalogue, son cache et sa liste de noms autorisés : un script publié rejette tout le catalogue dès qu'il y trouve un skill hors de sa liste (« Unknown skill in catalog »).

| Famille | Script source | Catalogue | Cache | Skills |
| --- | --- | --- | --- | --- |
| Historique | `scripts/skill_updates.py` | `updates.json` | `~/.cache/barakasocial/skill-updates` | les cinq premiers skills |
| Visuels | `scripts/image_skill_updates.py` | `image-updates.json` | `~/.cache/barakasocial/image-skill-updates` | Image Finder (et l'ancien nom Meme Finder) |
| Autres | `scripts/more_skill_updates.py` | `more-updates.json` | `~/.cache/barakasocial/more-skill-updates` | les 16 autres |

N'ajoute jamais un nom à `updates.json` ni à `image-updates.json` : les installations de ces familles ne verraient plus aucune mise à jour. Le script de la famille Autres ignore les noms qu'il ne connaît pas : un nouveau skill rejoint `more-updates.json` en ajoutant son nom à `SKILLS` dans `scripts/more_skill_updates.py` (puis la même copie dans chaque skill de la famille et `MORE_UPDATES` dans `tests/workflow_lock.py`). Chaque copie reste identique au script source de sa famille. `scripts/build_more_update_catalog.py` refuse un ZIP sans ce script.

## Publier une version

Uniquement sur demande explicite de Kaba. Monte la `metadata.version` de chaque skill modifié, ajoute une note par skill du catalogue dans `RELEASE_NOTES` de `scripts/build_update_catalog.py`, committe et pousse sur `main`, puis lance :

```sh
python3 scripts/release.py 0.1.0-preview.20 --dry-run
python3 scripts/release.py 0.1.0-preview.20 --title "LinkedIn skills preview.20: ..." --notes-file ~/notes-preview.20.md
```

La commande s'arrête à la première erreur. Elle vérifie que `main` est propre et identique à `origin/main`, que les tests passent, que la release n'existe pas, qu'au moins un skill porte cette version que chaque skill du catalogue qui y passe a sa note de release (en français) et que chaque skill de `more-updates.json` est dans cette version ou déjà dans ce catalogue (ses anciens ZIP n'ont pas le script). Elle vide `dist/` puis package uniquement les skills de cette version (jamais un ancien ZIP), crée la prerelease GitHub avec exactement ces ZIP, attend qu'ils soient téléchargeables, active `updates.json`, `image-updates.json` et `more-updates.json` avec `--verify-published`, vérifie les autres ZIP, régénère `public-skills.json`, fait pointer les liens ZIP des README et de `docs/guide*.md` vers le nouveau tag, relance les tests, committe et pousse. `--dry-run` s'arrête après les vérifications et le packaging. `--resume` reprend après une erreur survenue une fois la release créée. Garde le fichier de notes hors du dépôt (l'arbre doit rester propre).

`public-skills.json` donne la version publiée de chaque skill (`python3 scripts/build_public_manifest.py --verify-published`). Les pages publiques de l'application le lisent sur GitHub : une release ne demande donc plus de pull request sur l'application. On en ouvre une seulement quand le texte d'une fiche change ou pour un nouveau skill.
