# Le système

La vue d'ensemble. Cliquer sur une étape ouvre son processus.

Les données font foi : posts publiés, stats et images. Les skills portent la méthode, les playbooks privés portent les preuves de chaque auteur.

```mermaid
flowchart TD
    SUJ["Sujet<br/>Topic Finder"] --> ECR["Écrire un post<br/>Post Writer + Hook Generator<br/>+ Takeaway Line (facultatif)"]
    ECR --> VER{"Verdict<br/>Post Analyzer"}
    VER -- faible --> ECR
    VER -- prêt --> IMG["Trouver une image<br/>Image Finder"]
    IMG --> MEM["Mème<br/>Image Meme"]
    IMG --> INF["Infographie<br/>Image Infographic"]
    IMG --> PUB(["Publication<br/>par l'auteur"])
    MEM --> PUB
    INF --> PUB
    PUB --> BIL["Bilan<br/>Performance Review"]
    BIL -.->|"playbook d'écriture"| ECR
    BIL -.->|"playbook visuel"| IMG
    click ECR href "#02-ecrire-un-post" "Ouvrir le processus"
    click VER href "#02-ecrire-un-post"
    click IMG href "#03-trouver-une-image"
    click MEM href "#04-meme"
    click INF href "#06-infographie"
    click BIL href "#05-bilan"
```

- Skills : `skills/` du dépôt. Playbooks et journal : `~/.config/barakasocial/` (privés).
- Règle : un skill par étape, un fichier par variante (formes, styles, variantes d'infographie).
- Skills d'image : préfixe `linkedin-image-*`. Image Finder aiguille, Image Meme et Image Infographic sont les spécialistes.
