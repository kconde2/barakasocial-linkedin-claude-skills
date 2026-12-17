# Flow map: linkedin-image-photo

Generated from `scripts/flow.json` and the shared `references/process.md` (do not edit by hand). Read it to see where you are and what can come next. `scripts/flow.py` stays the authority: it refuses a step out of order and an undeclared choice.

## Where this skill sits

Next steps of the other skills that lead here: `linkedin-image-finder`.
Next steps from here: `linkedin-comment-writer` (Premier commentaire (Comment Writer)), `linkedin-image-finder` (Un autre type d'image (Image Finder)).

Legend (French, as shown to the author): Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `direct` · photo, appel direct (9 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Image Photo · direct" as skill {
        state "1. contexte" as s_inputs
        state "2. recherche" as s_search
        state "3. sources et droits" as s_rights
        state "4. galerie" as s_gallery
        state "👤 5. choix" as s_choice
        state "6. contrôle" as s_verify
        state "👤 7. envoi" as s_save
        state "👤 8. association" as s_attach
        state "👤 9. suite" as s_next
        [*] --> s_inputs
        s_inputs --> s_search
        s_search --> s_rights
        s_rights --> s_gallery
        s_gallery --> s_choice
        s_choice --> s_verify
        s_verify --> s_save
        s_save --> s_attach
        s_attach --> s_next
        s_choice --> s_search : boucle
        s_verify --> s_search : boucle
        s_save --> s_search : boucle
        s_attach --> s_search : boucle
        s_next --> s_search : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Comment Writer · first" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    suite --> skill : Une autre photo (retour à 2. recherche)
    state "Image Finder · full" as k_image_finder
    suite --> k_image_finder : Un autre type d'image (Image Finder)
    suite --> [*] : Arrêter ici
    class s_verify,s_save,s_attach optional
```

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (first)
- `other` · Une autre photo : retour à l'étape `search`
- `type` · Un autre type d'image (Image Finder) : passe la main à `linkedin-image-finder` (full)
- `stop` · Arrêter ici : fin du parcours

## Mode `routed` · photo, routée par linkedin-image-finder (7 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Image Photo · routed" as skill {
        state "1. contexte" as s_inputs
        state "2. recherche" as s_search
        state "3. sources et droits" as s_rights
        state "4. galerie" as s_gallery
        state "👤 5. choix" as s_choice
        state "6. contrôle" as s_verify
        state "7. retour au routeur" as s_handback
        [*] --> s_inputs
        s_inputs --> s_search
        s_search --> s_rights
        s_rights --> s_gallery
        s_gallery --> s_choice
        s_choice --> s_verify
        s_verify --> s_handback
        s_choice --> s_search : boucle
        s_verify --> s_search : boucle
        s_handback --> s_search : boucle
        s_handback --> [*]
    }
    [*] --> skill
    skill --> [*]
    class s_verify optional
```
