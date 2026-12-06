# Processus

Chaque fichier `NN-nom.md` décrit un processus du système avec un diagramme Mermaid. GitHub les affiche directement.

Pour la page navigable : `python3 scripts/build_process_atlas.py`, puis ouvrir `docs/processus/index.html`.

Pour faire évoluer un processus : modifier son `.md`, relancer le script.

Le dossier [`flows/`](flows/README.md) montre les workflows verrouillés des skills, un diagramme par mode. Ces pages sont générées depuis chaque `skills/<skill>/scripts/flow.json` par `python3 scripts/build_flow_diagrams.py` : ne pas les modifier à la main. L'atlas les reprend dans un groupe « Workflows verrouillés ». Un nœud peut pointer vers un autre processus avec `click NOEUD href "#NN-nom"`.
