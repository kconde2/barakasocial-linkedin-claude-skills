# Evals de comportement / Behavior evals

## Français

Ces evals vérifient qu'un agent réel suit le workflow verrouillé d'un skill. Chaque cas envoie une demande à Claude Code en mode non interactif (`claude -p`) avec les skills installés, puis lit l'état laissé par `scripts/flow.py` : le mode choisi, les étapes atteintes ou non (par exemple, pas de versions écrites avant le choix de l'auteur), les citations de l'auteur aux étapes qui lui reviennent et la ligne « Étape n/N » dans la réponse.

Elles ne font pas partie des tests unitaires (`python3 -m unittest` ne les lance pas) : elles appellent un modèle, prennent plusieurs minutes et leur résultat peut varier d'un passage à l'autre.

Pré-requis :
- la commande `claude` installée et connectée (Claude Code, compte actif) ;
- les skills à tester installés dans `~/.claude/skills/` (copier `skills/<nom>/` pour tester cette version du dépôt).

Lancer tous les cas ou seulement certains :

```
python3 evals/evals.py
python3 evals/evals.py news client
```

Chaque cas affiche PASS ou FAIL avec la raison. Les sorties et l'état des flows sont écrits dans `evals/.runs/` (ignoré par git). Les cas de `cases.json` sont fictifs : personnes, entreprises, ville, journal et offres inventés. Le cas « post à partir d'une image » n'est pas fourni, faute d'image libre dans le dépôt : pour le tester, ajouter un cas local qui pointe vers une image à vous.

## English

These evals check that a real agent follows a skill's locked workflow. Each case sends a request to Claude Code in headless mode (`claude -p`) with the installed skills, then reads the state left by `scripts/flow.py`: the chosen mode, the steps reached or not (for example, no versions written before the author's choice), the author's quotes at the steps that belong to them and the "Étape n/N" line in the answer.

They are not part of the unit tests (`python3 -m unittest` does not run them): they call a model, take several minutes and their result can vary between runs.

Requirements:
- the `claude` command installed and logged in (Claude Code, active account);
- the skills under test installed in `~/.claude/skills/` (copy `skills/<name>/` to test this version of the repository).

Run every case, or some:

```
python3 evals/evals.py
python3 evals/evals.py news client
```

Each case prints PASS or FAIL with the reason. Outputs and flow state go to `evals/.runs/` (ignored by git). The cases in `cases.json` are synthetic: people, companies, town, newspaper and offers are invented. The "post from an image" case is not shipped, since the repository has no free image for it: to test it, add a local case pointing to an image of your own.
