# Flow map: linkedin-image-meme

Generated from `scripts/flow.json` and the shared `references/process.md` (do not edit by hand). Read it to see where you are and what can come next. `scripts/flow.py` stays the authority: it refuses a step out of order and an undeclared choice.

## Where this skill sits

Next steps of the other skills that lead here: `linkedin-post-writer-from-image`, `linkedin-image-finder`, `linkedin-image-meme-caption`, `linkedin-image-meme-programmerhumor`, `linkedin-image-meme-human`, `linkedin-image-meme-imgflip`.
Next steps from here: `linkedin-comment-writer` (Premier commentaire (Comment Writer)), `linkedin-image-finder` (Un autre type d'image (Image Finder)), `linkedin-image-meme-caption`, `linkedin-image-meme-programmerhumor`, `linkedin-image-meme-human`, `linkedin-image-meme-imgflip`.

Legend (French, as shown to the author): Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `direct` · mème, appel direct (10 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Image Meme · direct" as skill {
        state "1. post et mécanisme" as s_post
        state "👤 2. sources et nombre" as s_sources
        state "3. recherche par source" as s_search
        state "4. tableaux" as s_show
        state "👤 5. choix" as s_choice
        state "6. édition" as s_edit
        state "7. contrôle de l'image" as s_verify
        state "👤 8. enregistrement" as s_save
        state "👤 9. association de l'image" as s_attach
        state "👤 10. suite" as s_next
        [*] --> s_post
        s_post --> s_sources
        s_sources --> s_search
        s_search --> s_show
        s_show --> s_choice
        s_choice --> s_edit
        s_edit --> s_verify
        s_verify --> s_save
        s_save --> s_attach
        s_attach --> s_next
        s_choice --> s_search : boucle
        s_choice --> s_sources : boucle
        s_verify --> s_edit : boucle
        s_verify --> s_choice : boucle
        s_save --> s_edit : boucle
        s_save --> s_choice : boucle
        s_save --> s_search : boucle
        s_save --> s_sources : boucle
        s_attach --> s_edit : boucle
        s_attach --> s_choice : boucle
        s_next --> s_choice : boucle
        s_next --> s_sources : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Comment Writer" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    suite --> skill : Un autre mème (retour à 5. choix)
    suite --> skill : D'autres sources (retour à 2. sources et nombre)
    state "Image Finder" as k_image_finder
    suite --> k_image_finder : Un autre type d'image (Image Finder)
    suite --> [*] : Arrêter ici
    class s_edit,s_verify,s_save,s_attach optional
```

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer`
- `other` · Un autre mème : retour à l'étape `choice`
- `sources` · D'autres sources : retour à l'étape `sources`
- `type` · Un autre type d'image (Image Finder) : passe la main à `linkedin-image-finder`
- `stop` · Arrêter ici : fin du parcours

## Mode `routed` · mème, routé par linkedin-image-finder (7 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Image Meme · routed" as skill {
        state "👤 1. sources et nombre" as s_sources
        state "2. recherche par source" as s_search
        state "3. tableaux" as s_show
        state "👤 4. choix" as s_choice
        state "5. édition" as s_edit
        state "6. contrôle de l'image" as s_verify
        state "7. retour à l'appelant" as s_handback
        [*] --> s_sources
        s_sources --> s_search
        s_search --> s_show
        s_show --> s_choice
        s_choice --> s_edit
        s_edit --> s_verify
        s_verify --> s_handback
        s_choice --> s_search : boucle
        s_choice --> s_sources : boucle
        s_verify --> s_edit : boucle
        s_verify --> s_choice : boucle
        s_handback --> s_edit : boucle
        s_handback --> s_choice : boucle
        s_handback --> s_sources : boucle
        s_handback --> [*]
    }
    [*] --> skill
    skill --> [*]
    class s_edit,s_verify optional
```

## Mode `edit` · édition d'un mème déjà choisi par l'appelant (3 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Image Meme · edit" as skill {
        state "1. édition" as s_edit
        state "2. contrôle de l'image" as s_verify
        state "3. retour à l'appelant" as s_handback
        [*] --> s_edit
        s_edit --> s_verify
        s_verify --> s_handback
        s_verify --> s_edit : boucle
        s_handback --> s_edit : boucle
        s_handback --> [*]
    }
    [*] --> skill
    skill --> [*]
    class s_edit,s_verify optional
```
