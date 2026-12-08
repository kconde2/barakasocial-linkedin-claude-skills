# Evals de comportement / Behavior evals

## Français

Ces evals vérifient qu'un agent réel suit le workflow verrouillé d'un skill. Chaque cas envoie une demande à Claude Code en mode non interactif (`claude -p`) avec les skills installés, puis lit l'état laissé par `scripts/flow.py` : le mode choisi, les étapes atteintes ou non (par exemple, pas de versions écrites avant le choix de l'auteur), les citations de l'auteur aux étapes qui lui reviennent et la ligne « Étape n/N » dans la réponse.

Elles ne font pas partie des tests unitaires (`python3 -m unittest` ne les lance pas) : elles appellent un modèle, prennent plusieurs minutes et leur résultat peut varier d'un passage à l'autre.

Pré-requis :
- la commande `claude` installée et connectée (Claude Code, compte actif) ;
- les skills à tester installés dans `~/.claude/skills/` (copier `skills/<nom>/` pour tester cette version du dépôt).

Les cas sont rangés par famille : `cases.json` (écriture, vente, commentaires, accroches, angles, comparaison), `cases-images.json` (images et mèmes), `cases-writing.json` (analyse, phrase à emporter, post à partir d'une image, avec l'image inventée `assets/semaine-dev.png`) et `cases-profile.json` (profil, onboarding, analyse des performances, sujets). Un cas peut limiter ou ajouter des outils, vérifier le texte de la réponse pour un skill sans gardien et utiliser `{TMP}`, un dossier temporaire propre au cas. Le dossier privé `~/.config/barakasocial` est comparé avant et après : toute modification fait échouer le passage.

Lancer tous les cas ou seulement certains :

```
python3 evals/evals.py
python3 evals/evals.py news client
python3 evals/evals.py --cases evals/cases-images.json
python3 evals/evals.py --recheck            # relit les sorties enregistrées / recheck saved outputs
```

Chaque cas affiche PASS ou FAIL avec la raison. Les sorties et l'état des flows sont écrits dans `evals/.runs/` (ignoré par git). Les cas de `cases.json` sont fictifs : personnes, entreprises, ville, journal et offres inventés. 

## English

These evals check that a real agent follows a skill's locked workflow. Each case sends a request to Claude Code in headless mode (`claude -p`) with the installed skills, then reads the state left by `scripts/flow.py`: the chosen mode, the steps reached or not (for example, no versions written before the author's choice), the author's quotes at the steps that belong to them and the "Étape n/N" line in the answer.

They are not part of the unit tests (`python3 -m unittest` does not run them): they call a model, take several minutes and their result can vary between runs.

Requirements:
- the `claude` command installed and logged in (Claude Code, active account);
- the skills under test installed in `~/.claude/skills/` (copy `skills/<name>/` to test this version of the repository).

Cases are grouped by family: `cases.json` (writing, sales, comments, hooks, angles, comparison), `cases-images.json` (images and memes), `cases-writing.json` (analysis, takeaway line, post from an image, with the invented image `assets/semaine-dev.png`) and `cases-profile.json` (profile, onboarding, performance review, topics). A case can restrict or add tools, check the answer text for a skill without a gate and use `{TMP}`, a scratch folder of its own. The private folder `~/.config/barakasocial` is compared before and after: any change fails the run.

Run every case, or some:

```
python3 evals/evals.py
python3 evals/evals.py news client
python3 evals/evals.py --cases evals/cases-images.json
python3 evals/evals.py --recheck            # relit les sorties enregistrées / recheck saved outputs
```

Each case prints PASS or FAIL with the reason. Outputs and flow state go to `evals/.runs/` (ignored by git). The cases in `cases.json` are synthetic: people, companies, town, newspaper and offers are invented. 
