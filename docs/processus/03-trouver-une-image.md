# Trouver une image

Skill : Image Finder, l'aiguilleur des skills `linkedin-image-*`. Lit le playbook visuel. Écrit dans le journal seulement si l'utilisateur le demande. Les photos réelles sans légende partent vers Image Photo, les mèmes vers Image Meme, les infographies vers Image Infographic. L'image générée reste dans Image Finder.

```mermaid
flowchart TD
    A([Post]) --> S0["0/7 · Post prêt ?"]
    S0 -- faible --> CW{Choix}
    CW -- corriger --> W(["Écrire un post"])
    CW -- "continuer quand même" --> S1
    S0 -- prêt --> S1["1/7 · Image utile ?"]
    S1 -- non --> Z([Pas d'image])
    S1 -- oui --> S2["2/7 · Mécanisme + playbook visuel<br/>découpage choisi d'office : temps du post<br/>+ Winning layouts"]
    S2 --> TYP{"3/7 · Type d'image ?<br/>conseillé avec sa raison<br/>(proven only : types confirmés)"}
    TYP --> N{"Combien ?<br/>3 par défaut · 10 · 20<br/>si mème : sources en choix multiple<br/>ProgrammerHumor · Imgflip · Visages humains · Montage légendé<br/>nombre par source"}
    TYP -- "Pas d'image" --> Z
    N -- "Photo contextuelle" --> PH(["Image Photo<br/>vraies photos sans légende<br/>source, crédit et droits"])
    PH -. "photo choisie" .-> S6
    PH -. "autre type" .-> TYP
    N -- Mème --> M(["Image Meme"])
    N -- Infographie --> I(["Image Infographic"])
    N -- "Image générée" --> G["Pistes : mise en page<br/>fausse photo, cases, scène, faux écran"]
    N -- Mélange --> MIX["1 piste par type"]
    G --> ST{"Style de rendu ?"}
    ST -- "je le connais" --> G2["Style nommé"]
    ST -- "je ne sais pas" --> G3["Style recommandé<br/>+ 2 alternatives"]
    G2 --> T
    G3 --> T
    MIX --> T["Tableau dans le chat<br/>miniature ou maquette · découpage · case 1, 2, 3 · chute · pourquoi"]
    T --> LK["Regarder puis go<br/>ou un numéro"]
    LK --> EX{Sorties}
    EX -- Choisir --> S4["4/7 · Prompt"]
    EX -- "D'autres" --> N
    EX -- "Mon idée" --> S4
    EX -- "Changer de type" --> TYP
    EX -- Retour --> S2
    EX -- Arrêter --> STOP([Fin])
    M -. "image choisie" .-> S6
    I -. "infographie choisie" .-> S6
    M -. "autre type" .-> TYP
    I -. "autre type" .-> TYP
    S4 --> S5{"5/7 · L'agent sait générer ?"}
    S4 --> RS{"Même prompt,<br/>autre style ?"}
    RS -- oui --> ST
    S5 -- oui --> GEN["Génère"]
    S5 -- non --> HAND["Donne le prompt"]
    GEN --> S6["6/7 · Contrôle"]
    HAND --> S6
    S6 -- défaut --> FIX["Retouche ciblée"] --> S6
    S6 -- OK --> S7{"7/7 · Étape suivante ?"}
    Z --> S7
    S7 -- "recommandé" --> SAVE["Enregistrer dans BarakaSocial<br/>brouillon sans date + image<br/>droits inconnus : avertir avant transfert<br/>choix seul : aucun transfert"]
    S7 -- "autre image" --> TYP
    S7 -- "arrêter ici" --> STOP
    SAVE --> DIRECT{"Ajout explicite, fichier vu, brouillon vide et connecteur compatible autorisé ?"}
    DIRECT -- oui --> ADD["attach_approved_images puis transfert si prêt"]
    DIRECT -- non --> OLD["Accord de transfert puis aperçu et accord distinct"]
    ADD -- "associée ou déjà présente" --> CHECK
    ADD -- "décision requise" --> PAUSE["Isoler et demander une nouvelle décision"]
    OLD --> CHECK["Relecture du brouillon et du média exact"]
    CHECK --> PUB(["Publication par l'auteur"])
    PUB -.-> B(["Bilan"])
    click W href "#02-ecrire-un-post"
    click M href "#04-meme"
    click I href "#06-infographie"
    click B href "#05-bilan"
```

- Flux : verdict → type → spécialiste (Image Photo, Image Meme, Image Infographic ou génération dans Image Finder) → 3 pistes → choix → prompt ou montage → contrôle → enregistrer dans BarakaSocial.
- Enregistrer : proposé en premier si un connecteur BarakaSocial est disponible. Brouillon sans date, image envoyée puis confirmée par l'utilisateur. Sans connecteur : le texte et le fichier. Le journal visuel n'est plus proposé d'office.
- Photo contextuelle (`linkedin-image-photo`) : en direct ou via Image Finder. Pas de cases ni de source de mèmes. Montrer les photos et leur contexte avant le choix. En mode routé, rendre le fichier, les crédits et le statut des droits à Image Finder sans envoi.
- Mème : les sources sont demandées dans le même appel que le type, en bloc à choix multiple marqué « si mème » : ProgrammerHumor (en premier, conseillé), Imgflip, Visages humains et Montage légendé, sans option « les deux ». Le nombre vaut pour chaque source. Image Meme reçoit les sources et ne les redemande pas.
- Tableau affiché : écrire le fichier ne suffit pas, la réponse porte la directive d'affichage de l'hôte (`::preview` dans Hermes desktop), jamais une liste de grandes images. Quand l'hôte n'affiche le tableau qu'à la fin de la réponse : regarder, puis go, puis choisir.
- Si l'utilisateur nomme déjà le type (« je veux une infographie »), la question n'est pas reposée.
- Mises en page et styles de rendu de l'image générée : `skills/linkedin-image-finder/references/styles.md`. Le même prompt peut changer de style.
- Les aperçus : chaque image séparée, en petit, dans un tableau affiché dans le chat. Une image pas encore créée a une miniature maquette (cases dessinées avec leur texte, chute en rouge).
- Découpage : pour les formats à cases libres, Image Finder compte les temps du post (situation, montée, chute) et choisit les cases sans poser de question. La section `Winning layouts (apply by default)` du playbook privé passe en premier. Une proposition qui s'en écarte est signalée en une ligne. Catalogue partagé : `skills/linkedin-image-finder/references/panels.md`.
- Le découpage recommandé est transmis à Image Meme et Image Infographic. Les prompts sortent déjà découpés avec le texte exact de chaque case.
- Image fournie ou licence compatible : aucun justificatif demandé. Les crédits et filigranes restent en place. Même si les droits sont inconnus, tu peux chercher, préparer, afficher et choisir un rendu normal sans justificatif. Avant le transfert, un avertissement en gras accompagne le visuel exact. Dans la même question, choisis de continuer malgré l'incertitude, de changer d'image ou d'annuler. Le parcours historique exige un accord distinct après l'aperçu reçu. Aucun envoi à LinkedIn. Un aperçu privé reste local. Si l'usage est interdit ou incompatible, le skill propose une alternative.

**Les droits de réutilisation de cette image n'ont pas pu être vérifiés. Il vous appartient de vérifier que vous pouvez l'utiliser.**
