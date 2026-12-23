# Écrire un post

Le skill part de ce que tu apportes, même sans idée. Si ton intention est claire, il la reprend. Si toi seul peux la préciser, il te pose une question liée à ta situation. Le brief interne contient le sujet et l'intention ainsi que les faits et ton point de vue quand ils sont connus. Si tu demandes un texte, tu obtiens un seul post par défaut. Les variantes et le parcours guidé restent disponibles sur demande. Aucun enregistrement ni transfert sans accord.

```mermaid
flowchart LR
  A[Entrée] --> B{Intention claire ?}
  B -->|Oui| C[Sujet et intention]
  B -->|Non| D[Question ou pistes]
  D --> B
  C -->|Rédaction demandée| E[Texte et contrôles]
  C -->|Sujet seul| F[Choix du sujet]
```

## Parcours détaillé sur demande

Skills : Post Writer (aiguilleur, histoire, forme, écriture), Angle Finder (angle, avant l'histoire), Post Writer Sales (posts de vente), Post Writer From Image (post à partir d'une image), Hook Generator (accroche), Takeaway Line (phrase à emporter, facultatif), Post Analyzer (verdict), Post Compare Top (brouillon comparé aux meilleurs posts de l'auteur, facultatif). Lit le playbook d'écriture.

```mermaid
flowchart TD
    A([Matière ou post faible]) --> TY{"Type de post ?<br/>objectif, offre, demande"}
    TY -- "vente ou opportunité" --> SAL(["Post de vente<br/>Post Writer Sales, avec tout le contexte"])
    TY -- "à partir d'une image<br/>que l'auteur a déjà" --> PIM(["Post depuis une image<br/>Post Writer From Image, avec tout le contexte"])
    TY -- "autre post" --> ANQ{"Angle déjà choisi ?"}
    ANQ -- "oui : citer l'auteur" --> H
    ANQ -- non --> ANG["Angle (Angle Finder, mode routé)<br/>5 à 6 angles vraiment différents<br/>émotion · question ouverte · action du lecteur"]
    ANG --> CA{Choix}
    CA -- "un angle" --> H["Histoire de l'angle choisi<br/>1 à 3 en une phrase"]
    CA -- "d'autres / mon angle" --> ANG
    PF([Post déjà écrit]) --> VR["Verdict en tableau<br/>faits · scène inventée · qui parle<br/>quelqu'un en face · chute · phrase à emporter<br/>lien ou promo · taux du playbook"]
    VR -. "post de vente : proposer<br/>les critères de Post Writer Sales" .-> SAL
    VR --> CVR{Choix}
    CVR -. "comparer à mes meilleurs posts" .-> BEN(["Post Compare Top<br/>famille de référence · ingrédients<br/>une correction prioritaire"])
    BEN -. "appliquer la correction" .-> FIX
    CVR -- "faible : parcours complet" --> H
    CVR -- "faible : correction ciblée" --> FIX
    CVR -- prêt --> NEXT
    H --> CH{Choix}
    CH -- "une histoire" --> F["Forme<br/>3 à 5 du catalogue<br/>priorité aux formes confirmées"]
    CH -- "d'autres / mon idée" --> H
    CH -- "retour à l'angle" --> ANG
    F --> CF{Choix}
    CF -- "une forme" --> Q["Pourquoi lui : scène vue ou vécu, dit ou à deviner<br/>(noté dans la fiche, 1 question facultative, jamais le produit)<br/>un fait au passé puis la leçon au présent<br/>une vraie personne agit, pas de conseil abstrait<br/>qui parle · à qui · pourquoi maintenant si actu"]
    CF -- "d'autres / retour" --> F
    Q --> VX["3 versions · 3 voix<br/>ironique, aveu, chiffres…<br/>côte à côte"]
    VX --> CV{Choix}
    CV -- "une version / combiner / modifier" --> TL{"Phrase à emporter ?<br/>(au milieu ou à la fin)"}
    TL -- "présente ou inutile" --> V{"Verdict<br/>Post Analyzer"}
    TL -- "absente" --> TK["Phrase à emporter (Takeaway Line)<br/>facultatif · 3 propositions tirées du post"]
    TK --> CT{Choix}
    CT -- "une phrase / modifier" --> V
    CT -- "d'autres" --> TK
    CT -- "aucune" --> V
    CV -- "d'autres voix" --> VX
    CV -- "retour" --> F
    V -- "à renforcer" --> FIX["Correction ciblée<br/>(ex. la chute), avec choix"] --> V
    V -- prêt --> NEXT{"Étape suivante ?<br/>une question, la recommandée en premier"}
    NEXT -- image --> IMG(["Trouver une image"])
    NEXT -- "phrase à emporter" --> TK
    NEXT -- "analyse officielle" --> V
    NEXT -- enregistrer --> SAVE(["Brouillon BarakaSocial<br/>avec accord"])
    NEXT -- "arrêter ici" --> STOP([Fin])
    click IMG href "#03-trouver-une-image"
    click ANG href "#11-trouver-un-angle"
    click BEN href "#12-comparer-un-brouillon"
    click SAL href "#08-post-de-vente"
    click PIM href "#09-post-depuis-une-image"
```

- Aiguillage : avant l'histoire d'un nouveau post, Post Writer détermine le type de post. Vente ou opportunité (objectif opportunités, offre dans le brief, demande explicite) : Post Writer Sales avec la matière, le brief et les choix déjà faits. Post à partir d'une image que l'auteur fournit (mème, capture, photo) : Post Writer From Image, avec la même transmission. Si le spécialiste n'est pas installé, Post Writer le dit et propose de l'installer. La table de routage accueillera d'autres spécialistes (histoire, opinion, calcul).
- Angle : pour un nouveau post sans angle choisi, Post Writer appelle Angle Finder en mode routé. Un angle ouvre une autre discussion et finit sur une autre chute ; raconter le même point autrement (forme, voix, blague) n'est pas un angle. L'auteur choisit, Angle Finder rend la fiche de l'angle et Post Writer énonce l'histoire de cet angle. Absent : Post Writer le dit, propose de l'installer ou propose lui-même 5 à 6 angles avec les mêmes critères. Angle ou histoire déjà choisis par l'auteur : étape sautée en citant ses mots.
- Compris en 1 seconde : la relecture vérifie que chaque bloc se comprend à la première lecture (qui fait quoi et ce que ça change, sans formule ambiguë) et que la question ouverte reste ouverte jusqu'à la chute.
- Forme : la voix de l'auteur reste la même. La matière guide la structure, sans automatisme ni alternance forcée. Si l'échange porte l'idée, le dialogue peut revenir sans inventer de répliques.
- Catalogue des formes : `skills/linkedin-post-writer/references/forms.md`. Catalogue des voix : `references/voices.md`.
- Phrase à emporter : Post Writer signale seulement son absence. Takeaway Line ajoute ou remplace une ligne sans réécrire le post et peut conclure qu'elle n'est pas utile ou que le sujet est trop faible.
- Post déjà écrit : Post Writer ne réécrit rien sans accord. Il commence par le verdict en tableau puis propose le parcours complet ou une correction ciblée si le post est faible, les étapes suivantes s'il est prêt.
- Alertes du playbook : sujet LinkedIn ou ses outils, promo, lien dans le texte.
- Comparer à ses meilleurs posts : après le verdict, Post Compare Top (facultatif) pose le brouillon à côté des posts publiés de l'auteur de la même famille et des ingrédients confirmés du playbook. Sa correction prioritaire revient à Post Writer en correction ciblée ou en affinage.
