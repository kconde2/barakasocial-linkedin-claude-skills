# Flow map: linkedin-image-meme-programmerhumor

Generated from `scripts/flow.json` and the shared `references/process.md` (do not edit by hand). Read it to see where you are and what can come next. `scripts/flow.py` stays the authority: it refuses a step out of order and an undeclared choice.

## Where this skill sits

Next steps of the other skills that lead here: `linkedin-image-meme`.
Next steps from here: `linkedin-image-meme`.

Legend (French, as shown to the author): Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `routed` · recherche ProgrammerHumor pour linkedin-image-meme (6 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Image Meme Programmerhumor · routed" as skill {
        state "1. entrées" as s_inputs
        state "2. recherche" as s_search
        state "3. inspection et filtre" as s_inspect
        state "4. classement" as s_rank
        state "5. tableau" as s_table
        state "6. retour au routeur" as s_handback
        [*] --> s_inputs
        s_inputs --> s_search
        s_search --> s_inspect
        s_inspect --> s_rank
        s_rank --> s_table
        s_table --> s_handback
        s_handback --> s_search : boucle
        s_handback --> s_inputs : boucle
        s_handback --> [*]
    }
    [*] --> skill
    skill --> [*]
```

## Mode `direct` · recherche ProgrammerHumor, appel direct (12 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Image Meme Programmerhumor · direct" as skill {
        state "1. entrées" as s_inputs
        state "2. recherche" as s_search
        state "3. inspection et filtre" as s_inspect
        state "4. classement" as s_rank
        state "5. tableau" as s_table
        state "6. affichage" as s_show
        state "👤 7. choix" as s_choice
        state "8. édition" as s_edit
        state "9. contrôle de l'image" as s_verify
        state "👤 10. enregistrement" as s_save
        state "👤 11. association de l'image" as s_attach
        state "👤 12. suite" as s_next
        [*] --> s_inputs
        s_inputs --> s_search
        s_search --> s_inspect
        s_inspect --> s_rank
        s_rank --> s_table
        s_table --> s_show
        s_show --> s_choice
        s_choice --> s_edit
        s_edit --> s_verify
        s_verify --> s_save
        s_save --> s_attach
        s_attach --> s_next
        s_choice --> s_search : boucle
        s_choice --> s_inputs : boucle
        s_verify --> s_edit : boucle
        s_verify --> s_choice : boucle
        s_save --> s_edit : boucle
        s_save --> s_choice : boucle
        s_save --> s_search : boucle
        s_attach --> s_edit : boucle
        s_attach --> s_choice : boucle
        s_next --> s_choice : boucle
        s_next --> s_search : boucle
        s_next --> [*]
    }
    [*] --> skill
    skill --> [*]
    class s_verify,s_save,s_attach optional
```
