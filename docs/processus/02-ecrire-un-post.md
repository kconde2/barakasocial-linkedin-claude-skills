# Écrire un post

Skills : Post Writer (histoire, forme, écriture), Hook Generator (accroche), Takeaway Line (phrase à emporter, facultatif), Post Analyzer (verdict). Lit le playbook d'écriture.

```mermaid
flowchart TD
    A([Matière ou post faible]) --> H["Histoire<br/>2 ou 3 en une phrase"]
    H --> CH{Choix}
    CH -- "une histoire" --> F["Forme<br/>3 à 5 du catalogue<br/>priorité aux formes confirmées"]
    CH -- "d'autres / mon idée" --> H
    F --> CF{Choix}
    CF -- "une forme" --> Q["Qui parle · à qui · pourquoi maintenant<br/>(faits vrais, chiffres sourcés)"]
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
    V -- prêt --> IMG(["Trouver une image"])
    click IMG href "#03-trouver-une-image"
```

- Catalogue des formes : `skills/linkedin-post-writer/references/forms.md`. Catalogue des voix : `references/voices.md`.
- Phrase à emporter : Post Writer signale seulement son absence. Takeaway Line ajoute ou remplace une ligne sans réécrire le post et peut conclure qu'elle n'est pas utile ou que le sujet est trop faible.
- Alertes du playbook : sujet LinkedIn ou ses outils, promo, lien dans le texte.
