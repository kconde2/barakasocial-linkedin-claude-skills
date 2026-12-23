# Flow map: linkedin-post-writer-from-image

Generated from `scripts/flow.json` and the shared `references/process.md` (do not edit by hand). Read it to see where you are and what can come next. `scripts/flow.py` stays the authority: it refuses a step out of order and an undeclared choice.

## Where this skill sits

Next steps of the other skills that lead here: `linkedin-post-writer`.
Next steps from here: `linkedin-comment-writer` (Premier commentaire (Comment Writer)), `linkedin-post-analyzer` (Analyse officielle (Post Analyzer)), `linkedin-takeaway-line` (Phrase à emporter (Takeaway Line)), `linkedin-preferences` (Retenir une préférence (Préférences)), `linkedin-image-meme`.

Legend (French, as shown to the author): Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `full` · post à partir d'une image (18 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Writer From Image · full" as skill {
        state "1. lecture de l'image" as s_read
        state "2. vérification de l'image" as s_verify
        state "👤 3. crédit et signalements" as s_credit
        state "4. pourquoi" as s_why
        state "👤 5. angles" as s_angle
        state "👤 6. un post ou des versions" as s_count
        state "7. fiche" as s_brief
        state "8. versions" as s_versions
        state "9. contrôle" as s_check
        state "10. relecture" as s_review
        state "👤 11. choix" as s_choice
        state "👤 12. adapter l'image ?" as s_adapt
        state "13. retouche" as s_edit
        state "👤 14. retouche validée" as s_edit_ok
        state "👤 15. avant l'enregistrement" as s_finish
        state "👤 16. enregistrement" as s_save
        state "👤 17. association de l'image" as s_attach
        state "👤 18. suite" as s_next
        [*] --> s_read
        s_read --> s_verify
        s_verify --> s_credit
        s_credit --> s_why
        s_why --> s_angle
        s_angle --> s_count
        s_count --> s_brief
        s_brief --> s_versions
        s_versions --> s_check
        s_check --> s_review
        s_review --> s_choice
        s_choice --> s_adapt
        s_adapt --> s_edit
        s_edit --> s_edit_ok
        s_edit_ok --> s_finish
        s_finish --> s_save
        s_save --> s_attach
        s_attach --> s_next
        s_choice --> s_angle : boucle
        s_choice --> s_count : boucle
        s_choice --> s_brief : boucle
        s_choice --> s_versions : boucle
        s_adapt --> s_choice : boucle
        s_adapt --> s_versions : boucle
        s_edit_ok --> s_edit : boucle
        s_edit_ok --> s_adapt : boucle
        s_finish --> s_adapt : boucle
        s_finish --> s_choice : boucle
        s_finish --> s_versions : boucle
        s_save --> s_finish : boucle
        s_save --> s_adapt : boucle
        s_save --> s_choice : boucle
        s_save --> s_versions : boucle
        s_attach --> s_edit : boucle
        s_attach --> s_adapt : boucle
        s_next --> s_finish : boucle
        s_next --> s_adapt : boucle
        s_next --> s_versions : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Comment Writer · routed" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    k_comment_writer --> suite : retour
    state "Post Analyzer · routed" as k_post_analyzer
    suite --> k_post_analyzer : Analyse officielle (Post Analyzer)
    k_post_analyzer --> suite : retour
    state "Takeaway Line · routed" as k_takeaway_line
    suite --> k_takeaway_line : Phrase à emporter (Takeaway Line)
    k_takeaway_line --> suite : retour
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_credit,s_why,s_edit,s_edit_ok,s_finish,s_save,s_attach optional
```

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `analyze` · Analyse officielle (Post Analyzer) : passe la main à `linkedin-post-analyzer` (routed), qui rend la main ici
- `takeaway` · Phrase à emporter (Takeaway Line) : passe la main à `linkedin-takeaway-line` (routed), qui rend la main ici
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours

## Mode `compose` · rédaction directe depuis une image (13 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Writer From Image · compose" as skill {
        state "1. lecture de l'image" as s_read
        state "2. vérification de l'image" as s_verify
        state "👤 3. crédit et signalements" as s_credit
        state "4. sujet et intention" as s_discover
        state "5. rédaction" as s_draft
        state "6. contrôle" as s_check
        state "👤 7. adapter l'image ?" as s_adapt
        state "8. retouche" as s_edit
        state "👤 9. retouche validée" as s_edit_ok
        state "👤 10. avant l'enregistrement" as s_finish
        state "👤 11. enregistrement" as s_save
        state "👤 12. association de l'image" as s_attach
        state "👤 13. suite" as s_next
        [*] --> s_read
        s_read --> s_verify
        s_verify --> s_credit
        s_credit --> s_discover
        s_discover --> s_draft
        s_draft --> s_check
        s_check --> s_adapt
        s_adapt --> s_edit
        s_edit --> s_edit_ok
        s_edit_ok --> s_finish
        s_finish --> s_save
        s_save --> s_attach
        s_attach --> s_next
        s_adapt --> s_draft : boucle
        s_adapt --> s_discover : boucle
        s_edit --> s_draft : boucle
        s_edit --> s_discover : boucle
        s_edit_ok --> s_edit : boucle
        s_edit_ok --> s_adapt : boucle
        s_edit_ok --> s_draft : boucle
        s_edit_ok --> s_discover : boucle
        s_finish --> s_adapt : boucle
        s_finish --> s_draft : boucle
        s_finish --> s_discover : boucle
        s_save --> s_finish : boucle
        s_save --> s_adapt : boucle
        s_save --> s_draft : boucle
        s_save --> s_discover : boucle
        s_attach --> s_edit : boucle
        s_attach --> s_adapt : boucle
        s_attach --> s_draft : boucle
        s_attach --> s_discover : boucle
        s_next --> s_finish : boucle
        s_next --> s_adapt : boucle
        s_next --> s_draft : boucle
        s_next --> s_discover : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Comment Writer · routed" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    k_comment_writer --> suite : retour
    state "Post Analyzer · routed" as k_post_analyzer
    suite --> k_post_analyzer : Analyse officielle (Post Analyzer)
    k_post_analyzer --> suite : retour
    state "Takeaway Line · routed" as k_takeaway_line
    suite --> k_takeaway_line : Phrase à emporter (Takeaway Line)
    k_takeaway_line --> suite : retour
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_credit,s_edit,s_edit_ok,s_finish,s_save,s_attach optional
```

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `analyze` · Analyse officielle (Post Analyzer) : passe la main à `linkedin-post-analyzer` (routed), qui rend la main ici
- `takeaway` · Phrase à emporter (Takeaway Line) : passe la main à `linkedin-takeaway-line` (routed), qui rend la main ici
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours
