# Flow map: linkedin-image-meme-caption

Generated from `scripts/flow.json` and the shared `references/process.md` (do not edit by hand). Read it to see where you are and what can come next. `scripts/flow.py` stays the authority: it refuses a step out of order and an undeclared choice.

## Where this skill sits

Next steps of the other skills that lead here: `linkedin-image-meme`.
Next steps from here: `linkedin-comment-writer` (Premier commentaire (Comment Writer)), `linkedin-image-finder` (Un autre type d'image (Image Finder)), `linkedin-image-meme`.

Legend (French, as shown to the author): Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `routed` · Montage légendé pour Image Meme (7 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Image Meme Caption · routed" as skill {
        state "1. entrées" as s_inputs
        state "2. Montage légendé" as s_search
        state "3. inspection" as s_inspect
        state "4. droits" as s_rights
        state "5. galerie" as s_gallery
        state "6. contrôle des propositions" as s_check
        state "7. retour au routeur" as s_handback
        [*] --> s_inputs
        s_inputs --> s_search
        s_search --> s_inspect
        s_inspect --> s_rights
        s_rights --> s_gallery
        s_gallery --> s_check
        s_check --> s_handback
        s_check --> s_gallery : boucle
        s_check --> s_search : boucle
        s_check --> s_rights : boucle
        s_handback --> s_inputs : boucle
        s_handback --> s_search : boucle
        s_handback --> [*]
    }
    [*] --> skill
    skill --> [*]
```

## Mode `direct` · Montage légendé en direct (13 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Image Meme Caption · direct" as skill {
        state "1. entrées" as s_inputs
        state "2. Montage légendé" as s_search
        state "3. inspection" as s_inspect
        state "4. droits" as s_rights
        state "5. galerie" as s_gallery
        state "6. contrôle des propositions" as s_check
        state "7. affichage" as s_show
        state "👤 8. choix" as s_choice
        state "9. contrôle de l'image" as s_verify
        state "👤 10. enregistrement" as s_save
        state "👤 11. association de l'image" as s_attach
        state "12. vérification de l'association" as s_readback
        state "👤 13. suite" as s_next
        [*] --> s_inputs
        s_inputs --> s_search
        s_search --> s_inspect
        s_inspect --> s_rights
        s_rights --> s_gallery
        s_gallery --> s_check
        s_check --> s_show
        s_show --> s_choice
        s_choice --> s_verify
        s_verify --> s_save
        s_save --> s_attach
        s_attach --> s_readback
        s_readback --> s_next
        s_check --> s_gallery : boucle
        s_check --> s_search : boucle
        s_check --> s_rights : boucle
        s_choice --> s_inputs : boucle
        s_choice --> s_search : boucle
        s_choice --> s_gallery : boucle
        s_verify --> s_gallery : boucle
        s_verify --> s_choice : boucle
        s_save --> s_gallery : boucle
        s_save --> s_choice : boucle
        s_save --> s_search : boucle
        s_attach --> s_gallery : boucle
        s_attach --> s_choice : boucle
        s_next --> s_choice : boucle
        s_next --> s_search : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Comment Writer" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    suite --> skill : Un autre modèle (retour à 8. choix)
    suite --> skill : Une nouvelle recherche (retour à 2. Montage légendé)
    state "Image Finder" as k_image_finder
    suite --> k_image_finder : Un autre type d'image (Image Finder)
    suite --> [*] : Arrêter ici
    class s_save,s_attach optional
```

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer`
- `other` · Un autre modèle : retour à l'étape `choice`
- `search` · Une nouvelle recherche : retour à l'étape `search`
- `type` · Un autre type d'image (Image Finder) : passe la main à `linkedin-image-finder`
- `stop` · Arrêter ici : fin du parcours
