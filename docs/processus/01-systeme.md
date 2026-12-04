# Le système

La vue d'ensemble. Cliquer sur une étape ouvre son processus.

Les données font foi : posts publiés, stats et images. Les skills portent la méthode, les playbooks privés portent les preuves de chaque auteur.

```mermaid
flowchart TD
    ONB["0. Onboarding<br/>profil par sections<br/>reprise possible"] -.-> SUJ
    SUJ["Sujet<br/>Topic Finder"] --> ECR["Écrire un post<br/>Post Writer + Hook Generator<br/>+ Takeaway Line (facultatif)"]
    FINI(["Post déjà écrit"]) --> VER
    ECR --> VER{"Verdict<br/>Post Analyzer<br/>ou verdict rapide de Post Writer"}
    VER -- faible --> ECR
    VER -- prêt --> IMG["Trouver une image<br/>Image Finder"]
    IMG --> MEM["Mème<br/>Image Meme"]
    IMG --> INF["Infographie<br/>Image Infographic"]
    IMG --> ENR["Enregistrer dans BarakaSocial<br/>brouillon sans date + image<br/>avec accord"]
    MEM --> ENR
    INF --> ENR
    ENR --> PUB(["Publication<br/>par l'auteur"])
    PUB --> BIL["Bilan<br/>Performance Review"]
    BIL -.->|"playbook d'écriture"| ECR
    BIL -.->|"playbook visuel"| IMG
    click ONB href "#07-onboarding" "Ouvrir le processus"
    click ECR href "#02-ecrire-un-post" "Ouvrir le processus"
    click VER href "#02-ecrire-un-post"
    click FINI href "#02-ecrire-un-post"
    click IMG href "#03-trouver-une-image"
    click MEM href "#04-meme"
    click INF href "#06-infographie"
    click BIL href "#05-bilan"
```

- Fin de chaque skill : une seule question avec les 2 à 4 étapes suivantes possibles, la recommandée en premier, plus « arrêter ici ». Rien ne s'enchaîne sans le choix de l'utilisateur. Carte partagée : `references/process.md`, identique dans les 11 skills.
- Enregistrer : seulement avec un connecteur BarakaSocial et l'accord explicite de l'auteur. Brouillon sans date, image associée puis confirmée. Jamais de programmation ni de publication par les skills. Sans connecteur : le texte et le fichier.
- Onboarding (étape 0) : jamais un préalable. Un skill qui a besoin d'une section manquante la fait remplir sur place puis reprend sa tâche (voir l'onboarding).
- Profile Optimizer vit à côté du flux : profil (titre, à propos, bannière) appliqué à la main.
- Skills : `skills/` du dépôt. Playbooks et journal : `~/.config/barakasocial/` (privés).
- Règle : un skill par étape, un fichier par variante (formes, styles, variantes d'infographie).
- Skills d'image : préfixe `linkedin-image-*`. Image Finder aiguille, Image Meme et Image Infographic sont les spécialistes.
