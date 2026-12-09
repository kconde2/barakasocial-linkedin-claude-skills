# Flow map: linkedin-performance-review

Generated from `scripts/flow.json` and the shared `references/process.md` (do not edit by hand). Read it to see where you are and what can come next. `scripts/flow.py` stays the authority: it refuses a step out of order and an undeclared choice.

## Where this skill sits

Next steps of the other skills that lead here: none.
Next steps from here: `linkedin-topic-finder`, `linkedin-post-writer`.

Legend (French, as shown to the author): Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `review` · revue de ce qui a marché (8 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Performance Review · review" as skill {
        state "1. connexion" as s_connect
        state "2. période" as s_scope
        state "3. groupes" as s_groups
        state "4. description" as s_describe
        state "5. comparaison" as s_compare
        state "6. rapport" as s_report
        state "👤 7. mise à jour des playbooks" as s_update
        state "👤 8. suite" as s_next
        [*] --> s_connect
        s_connect --> s_scope
        s_scope --> s_groups
        s_groups --> s_describe
        s_describe --> s_compare
        s_compare --> s_report
        s_report --> s_update
        s_update --> s_next
        s_update --> s_scope : boucle
        s_update --> s_report : boucle
        s_next --> s_scope : boucle
        s_next --> [*]
    }
    [*] --> skill
    skill --> [*]
    class s_update optional
```
