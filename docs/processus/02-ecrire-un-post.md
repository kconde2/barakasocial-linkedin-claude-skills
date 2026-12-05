# Écrire un post

Skills : Post Writer (aiguilleur, histoire, forme, écriture), Post Writer Sales (posts de vente), Post Writer From Image (post à partir d'une image), Hook Generator (accroche), Takeaway Line (phrase à emporter, facultatif), Post Analyzer (verdict). Lit le playbook d'écriture.

```mermaid
flowchart TD
    A([Matière ou post faible]) --> TY{"Type de post ?<br/>objectif, offre, demande"}
    TY -- "vente ou opportunité" --> SAL(["Post de vente<br/>Post Writer Sales, avec tout le contexte"])
    TY -- "à partir d'une image<br/>que l'auteur a déjà" --> PIM(["Post depuis une image<br/>Post Writer From Image, avec tout le contexte"])
    TY -- "autre post" --> H["Histoire<br/>2 ou 3 en une phrase"]
    PF([Post déjà écrit]) --> VR["Verdict en tableau<br/>faits · scène inventée · qui parle<br/>quelqu'un en face · chute · phrase à emporter<br/>lien ou promo · taux du playbook"]
    VR -. "post de vente : proposer<br/>les critères de Post Writer Sales" .-> SAL
    VR --> CVR{Choix}
    CVR -- "faible : parcours complet" --> H
    CVR -- "faible : correction ciblée" --> FIX
    CVR -- prêt --> NEXT
    H --> CH{Choix}
    CH -- "une histoire" --> F["Forme<br/>3 à 5 du catalogue<br/>priorité aux formes confirmées"]
    CH -- "d'autres / mon idée" --> H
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
    click SAL href "#08-post-de-vente"
    click PIM href "#09-post-depuis-une-image"
```

- Aiguillage : avant l'histoire d'un nouveau post, Post Writer détermine le type de post. Vente ou opportunité (objectif opportunités, offre dans le brief, demande explicite) : Post Writer Sales avec la matière, le brief et les choix déjà faits. Post à partir d'une image que l'auteur fournit (mème, capture, photo) : Post Writer From Image, avec la même transmission. Si le spécialiste n'est pas installé, Post Writer le dit et propose de l'installer. La table de routage accueillera d'autres spécialistes (histoire, opinion, calcul).
- Catalogue des formes : `skills/linkedin-post-writer/references/forms.md`. Catalogue des voix : `references/voices.md`.
- Phrase à emporter : Post Writer signale seulement son absence. Takeaway Line ajoute ou remplace une ligne sans réécrire le post et peut conclure qu'elle n'est pas utile ou que le sujet est trop faible.
- Post déjà écrit : Post Writer ne réécrit rien sans accord. Il commence par le verdict en tableau puis propose le parcours complet ou une correction ciblée si le post est faible, les étapes suivantes s'il est prêt.
- Alertes du playbook : sujet LinkedIn ou ses outils, promo, lien dans le texte.
