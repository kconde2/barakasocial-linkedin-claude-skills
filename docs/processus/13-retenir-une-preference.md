# Retenir une préférence

Skill : Preferences (Précilia). Garde dans le profil les règles de forme que l'auteur choisit, seulement après sa validation, règle par règle. Directement ou appelé par un skill d'écriture (suite « Retenir une préférence », mode routé). N'écrit que le profil privé.

```mermaid
flowchart TD
    A(["Demande directe<br/>retiens que · relève · montre mes préférences"]) --> R["1. Lecture<br/>preferences · preferences_refused · voice · avoid<br/>playbook en lecture seule"]
    CALL(["Post Writer, Post Analyzer, Compare Top…<br/>suite « Retenir une préférence »"]) -- "mode routé" --> R
    R --> C["2. Relevé<br/>règle exacte · portée · exemple avant → après · source<br/>signal : l'auteur le dit ou corrige la forme"]
    C --> RIEN{"Une préférence ?"}
    RIEN -- non --> STOP0(["Le dire<br/>routé : retour à l'appelant"])
    RIEN -- oui --> K["3. Contrôle<br/>doublon · conflit avec voice, avoid ou le playbook · déjà refusée"]
    K --> P["4. Proposition<br/>tableau : action · règle · portée · exemple · conflit"]
    P --> D{"5. Décision, une question par règle<br/>valider · refuser · préciser"}
    D -- "préciser" --> C
    D -- "valider ou refuser" --> W["6. Écriture<br/>règles validées dans preferences<br/>refus dans preferences_refused<br/>fichier relu"]
    W -- "mode routé" --> BACK(["Retour à l'appelant<br/>qui applique les règles"])
    W -- "mode direct" --> NX{"Suite ?"}
    NX -- "appliquer au post en cours" --> PW(["Post Writer<br/>affinage, mise à jour après un oui"])
    NX -- "une autre préférence" --> C
    NX -- "arrêter ici" --> STOP([Fin])
    click PW href "#02-ecrire-un-post"
    click CALL href "#02-ecrire-un-post"
```

- Signal : l'auteur dit une préférence durable (« je préfère », « toujours », « jamais », « arrête de ») ou corrige la forme d'un texte produit par un skill. Une correction de fait n'est pas une préférence. Rien n'est déduit en silence.
- Une préférence est le choix de l'auteur, pas un résultat mesuré : elle ne va jamais dans le playbook (Performance Review) ni dans les sections du profil (Onboarding).
- Rien n'est écrit sans un oui donné après la question, règle par règle. La règle écrite est celle que l'auteur a vue. Une règle refusée n'est plus proposée.
- Tous les skills qui écrivent un texte appliquent ensuite les règles de leur portée, comme `voice` et `avoid`.
