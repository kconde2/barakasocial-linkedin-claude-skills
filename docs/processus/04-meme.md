# Mème

Skills : Image Meme (`linkedin-image-meme`, ex-Meme Finder), aiguilleur des sources de mèmes, appelé par Image Finder ou directement. Il confie chaque source à son spécialiste : Image Meme ProgrammerHumor (`linkedin-image-meme-programmerhumor`, mèmes déjà montés pour les développeurs) et Image Meme Imgflip (`linkedin-image-meme-imgflip`, modèles vides). Lit le playbook visuel.

```mermaid
flowchart TD
    A([Post + mécanisme + temps]) --> Q{"Sources et nombre<br/>un appel, un bloc par décision"}
    Q --> SRC["Sources : choix multiple<br/>ProgrammerHumor en premier, conseillé<br/>Imgflip<br/>pas d'option « les deux »"]
    Q --> NB["Nombre : 3 par défaut<br/>valable pour chaque source"]
    SRC -- "ProgrammerHumor coché" --> PH["Image Meme ProgrammerHumor<br/>search?q=mots-clés en anglais<br/>mèmes déjà montés"]
    SRC -- "Imgflip coché" --> IF["Image Meme Imgflip<br/>modèles vides<br/>cherchés par mécanisme"]
    NB -.-> PH
    NB -.-> IF
    PH --> INS["Regarder chaque image<br/>compter les cases, repérer la chute<br/>écarter les mèmes déjà utilisés<br/>dans la campagne ou la série<br/>un grand classique au plus"]
    IF --> INS
    INS --> RK["Classer selon Winning layouts<br/>cases nettes + chute en dernier d'abord<br/>un seul bloc ensuite, signalé"]
    RK --> T["Un tableau par source, ProgrammerHumor d'abord<br/>miniature · découpage · case 1, 2, 3 · chute · pourquoi<br/>aucun mème dans les deux tableaux"]
    T --> LOOK["Regarder<br/>tableau affiché dans le chat<br/>puis go ou un numéro"]
    LOOK --> EX{Sorties}
    EX -- Choisir --> ED["Monter ou adapter<br/>texte en français, réplique changée"]
    EX -- "D'autres" --> Q
    EX -- "Changer de sources" --> Q
    EX -- "Mon idée" --> ED
    EX -- "Autre type d'image" --> BACK(["Trouver une image"])
    ED --> CK["Contrôle<br/>texte exact, restes de l'ancien texte<br/>lisible mobile"]
    CK -- défaut --> ED
    CK -- OK --> OUT{"Image prête"}
    OUT -- "lancé par Image Finder" --> RET(["Retour à Image Finder"])
    OUT -- "lancé seul" --> SAVE["Enregistrer dans BarakaSocial<br/>brouillon + image, avec accord"]
    click BACK href "#03-trouver-une-image"
```

- Les sources ne sont jamais choisies d'office. Image Finder les demande avec le type d'image et les transmet, sinon Image Meme les demande avec le nombre.
- Le nombre vaut pour chaque source cochée : ProgrammerHumor et Imgflip avec 3 donnent 3 + 3 propositions. Une source ne complète jamais le quota de l'autre ; si elle trouve moins de candidats vérifiés, le tableau en montre moins et le dit.
- Les spécialistes cherchent, regardent et classent. Image Meme affiche les tableaux, demande le choix et monte le mème. Ajouter une source = une ligne dans la table de routage et un spécialiste.
- Tableaux dans la conversation (dans Hermes desktop avec `::preview`). Quand l'hôte ne les affiche qu'à la fin de la réponse : d'abord le tableau, puis la question quand l'utilisateur dit go. Un numéro donné directement est le choix.
- Classement par découpage dans les deux sources. Au montage les cases restent : une phrase courte par case, la chute dans la dernière.
