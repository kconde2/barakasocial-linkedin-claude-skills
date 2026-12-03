# Mème

Skill : Image Meme (`linkedin-image-meme`, ex-Meme Finder), appelé par Image Finder ou directement.

```mermaid
flowchart TD
    A([Post + mécanisme + nombre]) --> SRC{Source}
    SRC -- "Mème vide" --> IF["Imgflip<br/>modèles à légender"]
    SRC -- "Mème monté" --> PH["ProgrammerHumor<br/>search?q=mots-clés en anglais"]
    IF --> INS["Ouvrir et regarder chaque image"]
    PH --> INS
    INS --> T["Petit tableau<br/>miniature · lien · pourquoi · texte proposé"]
    T --> EX{Sorties}
    EX -- Choisir --> ED["Monter ou adapter<br/>texte en français, réplique changée"]
    EX -- "D'autres" --> SRC
    EX -- "Mon idée" --> ED
    EX -- "Autre type d'image" --> BACK(["Trouver une image"])
    ED --> CK["Contrôle<br/>texte exact, lisible mobile"]
    CK -- défaut --> ED
    CK -- OK --> OUT(["Image prête"])
    click BACK href "#03-trouver-une-image"
```

- Jamais un seul mème choisi d'office : toujours plusieurs en aperçu.
