# Flow map: linkedin-image-finder

Generated from `scripts/flow.json` and the shared `references/process.md` (do not edit by hand). Read it to see where you are and what can come next. `scripts/flow.py` stays the authority: it refuses a step out of order and an undeclared choice.

## Where this skill sits

Next steps of the other skills that lead here: `linkedin-post-writer`, `linkedin-post-writer-sales`, `linkedin-post-analyzer`, `linkedin-image-meme`, `linkedin-image-photo`, `linkedin-image-meme-caption`, `linkedin-image-infographic`, `linkedin-image-meme-programmerhumor`, `linkedin-image-meme-human`, `linkedin-image-meme-imgflip`.
Next steps from here: `linkedin-comment-writer` (Premier commentaire (Comment Writer)), `linkedin-post-writer`, `linkedin-image-meme`, `linkedin-image-photo`, `linkedin-image-infographic`.

Legend (French, as shown to the author): Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `full` · trouver une image pour un post (13 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Image Finder · full" as skill {
        state "1. post prêt ?" as s_ready
        state "👤 2. post faible" as s_weak
        state "3. besoin d'image" as s_need
        state "4. mécanisme" as s_mechanism
        state "👤 5. type d'image" as s_type
        state "6. propositions" as s_proposals
        state "👤 7. choix" as s_choice
        state "8. prompt final" as s_prompt
        state "9. génération" as s_generate
        state "10. contrôle de l'image" as s_verify
        state "👤 11. enregistrement" as s_save
        state "👤 12. association de l'image" as s_attach
        state "👤 13. suite" as s_next
        [*] --> s_ready
        s_ready --> s_weak
        s_weak --> s_need
        s_need --> s_mechanism
        s_mechanism --> s_type
        s_type --> s_proposals
        s_proposals --> s_choice
        s_choice --> s_prompt
        s_prompt --> s_generate
        s_generate --> s_verify
        s_verify --> s_save
        s_save --> s_attach
        s_attach --> s_next
        s_proposals --> s_type : boucle
        s_choice --> s_proposals : boucle
        s_choice --> s_type : boucle
        s_choice --> s_mechanism : boucle
        s_generate --> s_prompt : boucle
        s_generate --> s_choice : boucle
        s_verify --> s_generate : boucle
        s_verify --> s_prompt : boucle
        s_verify --> s_choice : boucle
        s_verify --> s_proposals : boucle
        s_save --> s_prompt : boucle
        s_save --> s_choice : boucle
        s_save --> s_proposals : boucle
        s_save --> s_type : boucle
        s_save --> s_mechanism : boucle
        s_attach --> s_prompt : boucle
        s_attach --> s_choice : boucle
        s_attach --> s_proposals : boucle
        s_attach --> s_type : boucle
        s_next --> s_proposals : boucle
        s_next --> s_type : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Comment Writer" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    suite --> skill : Une autre image (retour à 6. propositions)
    suite --> skill : Un autre type d'image (retour à 5. type d'image)
    suite --> [*] : Arrêter ici
    class s_ready,s_weak,s_mechanism,s_type,s_proposals,s_choice,s_prompt,s_generate,s_verify,s_save,s_attach optional
```

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer`
- `other` · Une autre image : retour à l'étape `proposals`
- `type` · Un autre type d'image : retour à l'étape `type`
- `stop` · Arrêter ici : fin du parcours

## Mode `routed` · image pour un post déjà relu, appelée par une autre skill (11 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Image Finder · routed" as skill {
        state "1. besoin d'image" as s_need
        state "2. mécanisme" as s_mechanism
        state "👤 3. type d'image" as s_type
        state "4. propositions" as s_proposals
        state "👤 5. choix" as s_choice
        state "6. prompt final" as s_prompt
        state "7. génération" as s_generate
        state "8. contrôle de l'image" as s_verify
        state "👤 9. enregistrement" as s_save
        state "👤 10. association de l'image" as s_attach
        state "11. retour à l'appelant" as s_handback
        [*] --> s_need
        s_need --> s_mechanism
        s_mechanism --> s_type
        s_type --> s_proposals
        s_proposals --> s_choice
        s_choice --> s_prompt
        s_prompt --> s_generate
        s_generate --> s_verify
        s_verify --> s_save
        s_save --> s_attach
        s_attach --> s_handback
        s_proposals --> s_type : boucle
        s_choice --> s_proposals : boucle
        s_choice --> s_type : boucle
        s_choice --> s_mechanism : boucle
        s_generate --> s_prompt : boucle
        s_generate --> s_choice : boucle
        s_verify --> s_generate : boucle
        s_verify --> s_prompt : boucle
        s_verify --> s_choice : boucle
        s_verify --> s_proposals : boucle
        s_save --> s_prompt : boucle
        s_save --> s_choice : boucle
        s_save --> s_proposals : boucle
        s_save --> s_type : boucle
        s_save --> s_mechanism : boucle
        s_attach --> s_prompt : boucle
        s_attach --> s_choice : boucle
        s_attach --> s_proposals : boucle
        s_attach --> s_type : boucle
        s_handback --> s_proposals : boucle
        s_handback --> s_type : boucle
        s_handback --> [*]
    }
    [*] --> skill
    skill --> [*]
    class s_mechanism,s_type,s_proposals,s_choice,s_prompt,s_generate,s_verify,s_save,s_attach optional
```
