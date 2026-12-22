# Flow map: linkedin-comment-writer-reply

Generated from `scripts/flow.json` and the shared `references/process.md` (do not edit by hand). Read it to see where you are and what can come next. `scripts/flow.py` stays the authority: it refuses a step out of order and an undeclared choice.

## Where this skill sits

Next steps of the other skills that lead here: `linkedin-comment-writer`.
Next steps from here: none.

Legend (French, as shown to the author): Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `reply` · réponse à un commentaire (6 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Comment Writer Reply · reply" as skill {
        state "1. lecture" as s_read
        state "2. type de commentaire" as s_ctype
        state "3. réponse" as s_write
        state "4. contrôle" as s_check
        state "5. relecture" as s_review
        state "👤 6. il vous plaît ?" as s_like
        [*] --> s_read
        s_read --> s_ctype
        s_ctype --> s_write
        s_write --> s_check
        s_check --> s_review
        s_review --> s_like
        s_like --> s_write : boucle
        s_like --> s_ctype : boucle
        s_like --> [*]
    }
    [*] --> skill
    skill --> [*]
```
