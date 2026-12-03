# Processus

Chaque fichier `NN-nom.md` décrit un processus du système avec un diagramme Mermaid. GitHub les affiche directement.

Pour la page navigable : `python3 scripts/build_process_atlas.py`, puis ouvrir `docs/processus/index.html`.

Pour faire évoluer un processus : modifier son `.md`, relancer le script. Un nœud peut pointer vers un autre processus avec `click NOEUD href "#NN-nom"`.
