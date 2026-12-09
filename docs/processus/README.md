# Processus

Chaque fichier `NN-nom.md` décrit un processus du système avec un diagramme Mermaid. GitHub les affiche directement.

Pour la page navigable : `python3 scripts/build_process_atlas.py`, puis ouvrir `docs/processus/index.html`.

Pour faire évoluer un processus : modifier son `.md`, relancer le script.

Le dossier [`flows/`](flows/README.md) modélise le système en diagramme d'états UML à deux niveaux (Mermaid `stateDiagram-v2`) : la carte du système, un état par étape du processus avec ses skills dedans, puis une carte par skill et par mode, ses étapes dans un état composite, ses boucles et ses suites déclarées dans un losange de choix. Ces pages sont générées depuis chaque `skills/<skill>/scripts/flow.json` et le tableau de `references/process.md` par `python3 scripts/build_flow_diagrams.py` : ne pas les modifier à la main. Le même script écrit `skills/<skill>/references/flow-map.md`, la carte livrée avec chaque skill verrouillé pour que l'agent sache où il en est. L'atlas les reprend dans un groupe « Workflows verrouillés ». Un nœud peut pointer vers un autre processus avec `click NOEUD href "#NN-nom"`.
