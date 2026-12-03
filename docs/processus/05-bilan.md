# Bilan

Skill : Performance Review. Lecture seule sur BarakaSocial. Met à jour les playbooks après accord.

```mermaid
flowchart TD
    A(["Hebdo, mensuel ou premier playbook"]) --> P["Période<br/>stats à J+7 et plus"]
    P --> G["Groupes<br/>15 % meilleurs · 15 % moins bons<br/>impressions / médiane du trimestre"]
    G --> L["Étiquetage à l'aveugle<br/>sujet · forme · accroche · habitudes · image"]
    L --> C["Comparaison<br/>% meilleurs contre % moins bons"]
    C --> R["Règles existantes testées<br/>non soutenues = abandonnées"]
    R --> PR["Propositions<br/>5 changements max par playbook"]
    PR --> OK{Accord}
    OK -- oui --> WP["Playbook d'écriture"]
    OK -- oui --> VP["Playbook visuel"]
    OK -- non --> FIN([Rien n'est écrit])
    WP -.-> E(["Écrire un post"])
    VP -.-> I(["Trouver une image"])
    click E href "#02-ecrire-un-post"
    click I href "#03-trouver-une-image"
```

- Statuts : hypothèse, confirmée (même sens sur 2 bilans ou 2 périodes), abandonnée.
