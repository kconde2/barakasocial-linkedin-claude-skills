# Infographie

Skill : Image Infographic (`linkedin-image-infographic`), appelé par Image Finder ou directement. Lit le playbook visuel.

```mermaid
flowchart TD
    A(["Post + mécanisme + nombre<br/>(transmis par Image Finder ou demandés)"]) --> V{"Variante ?<br/>conseillée avec sa raison"}
    V -- "liste, checklist, tutoriel, sans chute" --> WARN["Alerte : explique au lieu de frapper<br/>+ preuve du playbook"]
    WARN --> V
    V -- "comparatif · avant / après · 2 cases · grille 2×2 · iceberg" --> P["3 pistes dans un tableau<br/>maquette · découpage · case 1, 2, 3 · chute · pourquoi"]
    P --> EX{Sorties}
    EX -- Choisir --> PR["Prompt final<br/>fond blanc, texte noir, accents rouges<br/>4:5 · 1080×1350"]
    EX -- "D'autres" --> P
    EX -- "Changer de variante" --> V
    EX -- "Autre type d'image" --> BACK(["Trouver une image"])
    EX -- Arrêter --> STOP([Fin])
    PR --> G{"L'agent sait générer ?"}
    G -- oui --> GEN["Génère"]
    G -- non --> HAND["Donne le prompt"]
    GEN --> CK["Contrôle<br/>texte exact, accents, ordre, chute lisible"]
    HAND --> CK
    CK -- défaut --> PR
    CK -- OK --> J{"Étape suivante"}
    J -- "lancé par Image Finder" --> RET(["Retour à Image Finder"])
    J -- "lancé seul" --> SAVE["Enregistrer dans BarakaSocial<br/>accord d'envoi puis aperçu et accord d'association"]
    click BACK href "#03-trouver-une-image"
```

- Variantes : `skills/linkedin-image-infographic/references/variants.md`. Ajouter une variante = ajouter une ligne.
- Seulement les chiffres et faits du post ou fournis avec une source. Toujours générée, jamais copiée.
- Chaque infographie finit par une chute en gros en bas, dans la dernière case.
- Le découpage suit les temps du post et la section `Winning layouts` du playbook privé, sans question en plus.
- En direct, en relais ou après retouche : conserver les crédits et le statut des droits. Droits inconnus : avertissement en gras sur le visuel exact et choix dans la demande de transfert. Association au brouillon seulement après accord distinct sur l'aperçu reçu.
