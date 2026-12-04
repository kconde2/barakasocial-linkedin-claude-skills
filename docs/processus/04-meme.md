# Mème

Skill : Image Meme (`linkedin-image-meme`, ex-Meme Finder), appelé par Image Finder ou directement.

```mermaid
flowchart TD
    A([Post + mécanisme + nombre]) --> SRC{Source}
    SRC -- "Mème vide" --> IF["Imgflip<br/>modèles à légender"]
    SRC -- "Mème monté" --> PH["ProgrammerHumor<br/>search?q=mots-clés en anglais"]
    IF --> INS["Ouvrir et regarder chaque image<br/>compter les cases, repérer la chute"]
    PH --> INS
    INS --> RK["Classer selon Winning layouts<br/>cases nettes + chute en dernier d'abord<br/>un seul bloc ensuite, signalé"]
    RK --> T["Tableau<br/>miniature · découpage · case 1, 2, 3 · chute · pourquoi"]
    T --> EX{Sorties}
    EX -- Choisir --> ED["Monter ou adapter<br/>texte en français, réplique changée"]
    EX -- "D'autres" --> SRC
    EX -- "Mon idée" --> ED
    EX -- "Autre type d'image" --> BACK(["Trouver une image"])
    ED --> CK["Contrôle<br/>texte exact, lisible mobile"]
    CK -- défaut --> ED
    CK -- OK --> OUT{"Image prête"}
    OUT -- "lancé par Image Finder" --> RET(["Retour à Image Finder"])
    OUT -- "lancé seul" --> SAVE["Enregistrer dans BarakaSocial<br/>brouillon + image, avec accord"]
    click BACK href "#03-trouver-une-image"
```

- Jamais un seul mème choisi d'office : toujours plusieurs en aperçu.
- Classement par découpage sur Imgflip comme sur ProgrammerHumor. Au montage les cases restent : une phrase courte par case, la chute dans la dernière.
