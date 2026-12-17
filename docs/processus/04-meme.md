# Mème

Skills : Image Meme (`linkedin-image-meme`, ex-Meme Finder), aiguilleur des sources de mèmes, appelé par Image Finder ou directement. Il confie chaque source à son spécialiste : Image Meme ProgrammerHumor (`linkedin-image-meme-programmerhumor`, mèmes déjà montés pour les développeurs), Image Meme Imgflip (`linkedin-image-meme-imgflip`, modèles vides), Image Meme Human (`linkedin-image-meme-human`, Visages humains) et Image Meme Caption (`linkedin-image-meme-caption`, Montage légendé). Lit le playbook visuel.

```mermaid
flowchart TD
    A([Post + mécanisme + temps]) --> Q{"Sources et nombre<br/>un appel, un bloc par décision"}
    Q --> SRC["Sources : choix multiple<br/>ProgrammerHumor en premier, conseillé<br/>Imgflip<br/>Visages humains<br/>Montage légendé<br/>pas d'option « les deux »"]
    Q --> NB["Nombre : 3 par défaut<br/>valable pour chaque source"]
    SRC -- "ProgrammerHumor coché" --> PH["Image Meme ProgrammerHumor<br/>search?q=mots-clés en anglais<br/>mèmes déjà montés"]
    SRC -- "Imgflip coché" --> IF["Image Meme Imgflip<br/>modèles vides<br/>cherchés par mécanisme"]
    SRC -- "Visages humains" --> HU["Image Meme Human<br/>même personne, deux réactions<br/>statut des droits et consentement"]
    SRC -- "Montage légendé" --> CAP["Image Meme Caption<br/>photo puis légende sur fond blanc<br/>ou titre puis deux lignes de contraste"]
    NB -.-> CAP
    CAP --> INS
    NB -.-> HU
    HU --> INS
    NB -.-> PH
    NB -.-> IF
    PH --> INS["Regarder chaque image<br/>compter les cases, repérer la chute<br/>écarter les mèmes déjà utilisés<br/>dans la campagne ou la série<br/>un grand classique au plus"]
    IF --> INS
    INS --> RK["Classer selon Winning layouts<br/>cases nettes + chute en dernier d'abord<br/>un seul bloc ensuite, signalé"]
    RK --> T["Un tableau par source, ProgrammerHumor d'abord<br/>miniature · découpage · case 1, 2, 3 · chute · pourquoi<br/>aucun doublon entre tableaux"]
    T --> LOOK["Regarder<br/>tableau affiché dans le chat<br/>puis go ou un numéro"]
    LOOK --> EX{Sorties}
    EX -- Choisir --> ED["Garder le rendu contrôlé ou adapter<br/>texte en français, réplique changée"]
    EX -- "D'autres" --> Q
    EX -- "Changer de sources" --> Q
    EX -- "Mon idée" --> ED
    EX -- "Autre type d'image" --> BACK(["Trouver une image"])
    ED --> CK["Contrôle<br/>texte exact, restes de l'ancien texte<br/>lisible mobile"]
    CK -- défaut --> ED
    CK -- OK --> OUT{"Image prête"}
    OUT -- "lancé par Image Finder" --> RET(["Retour à Image Finder"])
    OUT -- "lancé seul" --> SAVE["Enregistrer dans BarakaSocial<br/>accord d'envoi puis aperçu et accord d'association"]
    click BACK href "#03-trouver-une-image"
```

- Les sources ne sont jamais choisies d'office. Image Finder les demande avec le type d'image et les transmet, sinon Image Meme les demande avec le nombre.
- Le nombre vaut pour chaque source cochée : ProgrammerHumor et Imgflip avec 3 donnent 3 + 3 propositions. Une source ne complète jamais le quota de l'autre ; si elle trouve moins de candidats vérifiés, le tableau en montre moins et le dit.
- Les spécialistes cherchent, regardent et classent. Image Meme affiche les tableaux, demande le choix et monte le mème. Ajouter une source = une ligne dans la table de routage et un spécialiste.
- Tableaux dans la conversation (dans Hermes desktop avec `::preview`). Quand l'hôte ne les affiche qu'à la fin de la réponse : d'abord le tableau, puis la question quand l'utilisateur dit go. Un numéro donné directement est le choix.
- Classement par découpage dans chaque source. Au montage les cases restent : une phrase courte par case, la chute dans la dernière.
- Montage légendé : une photo au-dessus d'une légende sur fond blanc ou un titre puis deux lignes avec photos contrastées à gauche et texte à droite. Les sujets peuvent différer. En direct, le spécialiste demande le choix. En mode routé, il rend les aperçus, les crédits et le statut des droits à Image Meme pour un seul choix.
- Visages humains : recherche par mécanisme et émotions sur le web ou dans les albums autorisés. Choix direct si demandé. Droits inconnus : rendu normal, avertissement avant transfert. Refus : exclusion. Galerie avant les boutons. Après le choix, accord pour le brouillon puis accord distinct après l'aperçu envoyé. Historique local seulement après relecture de l'association.
- En direct, en relais ou après retouche : conserver les crédits et le statut des droits. Droits inconnus : avertissement en gras sur le visuel exact et choix dans la demande de transfert. Association au brouillon seulement après accord distinct sur l'aperçu reçu.
