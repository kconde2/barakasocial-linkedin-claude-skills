# Flow map: linkedin-image-infographic

Generated from `scripts/flow.json` and the shared `references/process.md` (do not edit by hand). Read it to see where you are and what can come next. `scripts/flow.py` stays the authority: it refuses a step out of order and an undeclared choice.

## Where this skill sits

Next steps of the other skills that lead here: `linkedin-image-finder`.
Next steps from here: `linkedin-image-finder`.

Legend (French, as shown to the author): Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `direct` · infographie, appel direct (10 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Image Infographic · direct" as skill {
        state "1. entrées" as s_inputs
        state "👤 2. variante et nombre" as s_variant
        state "3. propositions" as s_proposals
        state "👤 4. choix" as s_choice
        state "5. prompt final" as s_prompt
        state "6. génération" as s_generate
        state "7. contrôle de l'image" as s_verify
        state "👤 8. enregistrement" as s_save
        state "👤 9. association de l'image" as s_attach
        state "👤 10. suite" as s_next
        [*] --> s_inputs
        s_inputs --> s_variant
        s_variant --> s_proposals
        s_proposals --> s_choice
        s_choice --> s_prompt
        s_prompt --> s_generate
        s_generate --> s_verify
        s_verify --> s_save
        s_save --> s_attach
        s_attach --> s_next
        s_choice --> s_proposals : boucle
        s_choice --> s_variant : boucle
        s_verify --> s_generate : boucle
        s_verify --> s_prompt : boucle
        s_verify --> s_choice : boucle
        s_save --> s_prompt : boucle
        s_save --> s_choice : boucle
        s_save --> s_proposals : boucle
        s_save --> s_variant : boucle
        s_attach --> s_prompt : boucle
        s_attach --> s_choice : boucle
        s_next --> s_choice : boucle
        s_next --> s_variant : boucle
        s_next --> [*]
    }
    [*] --> skill
    skill --> [*]
    class s_prompt,s_generate,s_verify,s_save,s_attach optional
```

## Mode `routed` · infographie, routée par linkedin-image-finder (8 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Image Infographic · routed" as skill {
        state "1. entrées" as s_inputs
        state "👤 2. variante et nombre" as s_variant
        state "3. propositions" as s_proposals
        state "👤 4. choix" as s_choice
        state "5. prompt final" as s_prompt
        state "6. génération" as s_generate
        state "7. contrôle de l'image" as s_verify
        state "8. retour au routeur" as s_handback
        [*] --> s_inputs
        s_inputs --> s_variant
        s_variant --> s_proposals
        s_proposals --> s_choice
        s_choice --> s_prompt
        s_prompt --> s_generate
        s_generate --> s_verify
        s_verify --> s_handback
        s_choice --> s_proposals : boucle
        s_choice --> s_variant : boucle
        s_verify --> s_generate : boucle
        s_verify --> s_prompt : boucle
        s_verify --> s_choice : boucle
        s_handback --> s_prompt : boucle
        s_handback --> s_choice : boucle
        s_handback --> s_variant : boucle
        s_handback --> [*]
    }
    [*] --> skill
    skill --> [*]
    class s_prompt,s_generate,s_verify optional
```
