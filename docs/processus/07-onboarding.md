# Onboarding

Skill : Onboarding. Remplit le profil éditorial partagé section par section. On peut s'arrêter à la moitié et reprendre plus tard. Jamais un préalable.

```mermaid
flowchart TD
    A(["Demande de configurer le profil"]) --> L["Lire le profil<br/>sections faites, partielles, passées"]
    L --> O["Objectif de l'auteur<br/>découvert · confiance · expertise · opportunités"]
    O --> S{"Section proposée<br/>la plus utile à l'objectif d'abord"}
    J(["Un skill a besoin<br/>d'une section manquante"]) --> Q
    S --> Q["Pourquoi elle sert<br/>puis 3 questions max<br/>réponses pré-remplies = hypothèses avec source"]
    Q --> V{"Validation<br/>de l'auteur"}
    V -- oui --> W["Écriture fusionnée<br/>+ avancement onboarding"]
    V -- passer --> K["Section notée passée"]
    V -- non --> N(["Rien n'est écrit"])
    W --> R{"Appelé par un skill ?"}
    K --> R
    R -- oui --> T(["Reprise de la tâche<br/>là où elle s'était arrêtée"])
    R -- non --> E["Étape suivante<br/>autre section · sujet · post · arrêter"]
    E -.-> SUJ(["Trouver un sujet"])
    E -.-> ECR(["Écrire un post"])
    click SUJ href "#01-systeme"
    click ECR href "#02-ecrire-un-post"
```

- Sections : qui je suis (tous les objectifs), ma cible (confiance, expertise, opportunités), mes preuves (expertise, opportunités), mon offre (opportunités), mes références (facultative).
- Objectifs et sections exigées : être découvert, qui je suis ; créer la confiance, plus ma cible ; démontrer l'expertise, plus mes preuves ; générer des opportunités, plus mon offre.
- Au fil de l'eau : un skill qui a besoin d'une section manquante propose de la remplir sur place (cette section seulement) puis reprend sa tâche. « Continuer sans » reste possible : le skill dit ce qui sera plus faible.
- Aucun fait inventé : une preuve sans source n'est pas enregistrée, une hypothèse reste marquée « inferred » tant que l'auteur ne l'a pas confirmée.
- Fichier privé : `~/.config/barakasocial/editorial-profile.json`, champ `onboarding` pour l'avancement. Schéma : `references/profile-schema.md`.
