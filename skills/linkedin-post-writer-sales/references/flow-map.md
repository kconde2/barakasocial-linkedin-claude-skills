# Flow map: linkedin-post-writer-sales

Generated from `scripts/flow.json` and the shared `references/process.md` (do not edit by hand). Read it to see where you are and what can come next. `scripts/flow.py` stays the authority: it refuses a step out of order and an undeclared choice.

## Where this skill sits

Next steps of the other skills that lead here: `linkedin-topic-finder`, `linkedin-angle-finder`, `linkedin-post-writer`.
Next steps from here: `linkedin-post-analyzer` (Analyse officielle (Post Analyzer)), `linkedin-comment-writer` (Premier commentaire (Comment Writer)), `linkedin-preferences` (Retenir une préférence (Préférences)), `linkedin-image-finder`.

Legend (French, as shown to the author): Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `full` · post de vente (17 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Writer Sales · full" as skill {
        state "👤 1. profil" as s_profile
        state "2. fiche de l'offre" as s_sheet
        state "👤 3. contradictions" as s_conflicts
        state "👤 4. angle et type" as s_angle
        state "👤 5. histoire humaine" as s_story
        state "📌 6. interview" as s_material
        state "7. récap" as s_recap
        state "👤 8. forme" as s_form
        state "👤 9. un post ou des versions" as s_count
        state "10. fiche" as s_brief
        state "11. versions" as s_versions
        state "12. contrôle" as s_check
        state "13. relecture" as s_review
        state "👤 14. choix" as s_choice
        state "👤 15. enregistrement" as s_save
        state "👤 16. image" as s_image
        state "👤 17. suite" as s_next
        [*] --> s_profile
        s_profile --> s_sheet
        s_sheet --> s_conflicts
        s_conflicts --> s_angle
        s_angle --> s_story
        s_story --> s_material
        s_material --> s_recap
        s_recap --> s_form
        s_form --> s_count
        s_count --> s_brief
        s_brief --> s_versions
        s_versions --> s_check
        s_check --> s_review
        s_review --> s_choice
        s_choice --> s_save
        s_save --> s_image
        s_image --> s_next
        s_story --> s_angle : boucle
        s_form --> s_story : boucle
        s_form --> s_material : boucle
        s_choice --> s_angle : boucle
        s_choice --> s_story : boucle
        s_choice --> s_material : boucle
        s_choice --> s_form : boucle
        s_choice --> s_count : boucle
        s_choice --> s_brief : boucle
        s_choice --> s_versions : boucle
        s_save --> s_choice : boucle
        s_save --> s_versions : boucle
        s_image --> s_choice : boucle
        s_image --> s_versions : boucle
        s_next --> s_choice : boucle
        s_next --> s_versions : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Post Analyzer · routed" as k_post_analyzer
    suite --> k_post_analyzer : Analyse officielle (Post Analyzer)
    k_post_analyzer --> suite : retour
    state "Comment Writer · routed" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    k_comment_writer --> suite : retour
    suite --> skill : Post suivant de la série (nouveau parcours full)
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_profile,s_conflicts,s_story,s_form,s_save optional
```

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `analyze` · Analyse officielle (Post Analyzer) : passe la main à `linkedin-post-analyzer` (routed), qui rend la main ici
- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `next_post` · Post suivant de la série : nouveau parcours en mode `full`
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours

## Mode `verdict` · verdict sur un post de vente écrit (6 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Writer Sales · verdict" as skill {
        state "1. lecture" as s_read
        state "2. verdict 5 temps" as s_verdict
        state "👤 3. suite du verdict" as s_decision
        state "👤 4. enregistrement" as s_save
        state "👤 5. image" as s_image
        state "👤 6. suite" as s_next
        [*] --> s_read
        s_read --> s_verdict
        s_verdict --> s_decision
        s_decision --> s_save
        s_save --> s_image
        s_image --> s_next
        s_save --> s_decision : boucle
        s_image --> s_decision : boucle
        s_next --> s_decision : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Post Analyzer · routed" as k_post_analyzer
    suite --> k_post_analyzer : Analyse officielle (Post Analyzer)
    k_post_analyzer --> suite : retour
    state "Comment Writer · routed" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    k_comment_writer --> suite : retour
    suite --> skill : Post suivant de la série (nouveau parcours full)
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_save optional
```

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `analyze` · Analyse officielle (Post Analyzer) : passe la main à `linkedin-post-analyzer` (routed), qui rend la main ici
- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `next_post` · Post suivant de la série : nouveau parcours en mode `full`
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours

## Mode `edit` · correction d'un post de vente (8 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Writer Sales · edit" as skill {
        state "1. lecture" as s_read
        state "👤 2. correction" as s_edit
        state "3. contrôle" as s_check
        state "4. relecture" as s_review
        state "👤 5. validation" as s_approve
        state "👤 6. enregistrement" as s_save
        state "👤 7. image" as s_image
        state "👤 8. suite" as s_next
        [*] --> s_read
        s_read --> s_edit
        s_edit --> s_check
        s_check --> s_review
        s_review --> s_approve
        s_approve --> s_save
        s_save --> s_image
        s_image --> s_next
        s_approve --> s_edit : boucle
        s_save --> s_approve : boucle
        s_save --> s_edit : boucle
        s_image --> s_approve : boucle
        s_image --> s_edit : boucle
        s_next --> s_edit : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Post Analyzer · routed" as k_post_analyzer
    suite --> k_post_analyzer : Analyse officielle (Post Analyzer)
    k_post_analyzer --> suite : retour
    state "Comment Writer · routed" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    k_comment_writer --> suite : retour
    suite --> skill : Post suivant de la série (nouveau parcours full)
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_save optional
```

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `analyze` · Analyse officielle (Post Analyzer) : passe la main à `linkedin-post-analyzer` (routed), qui rend la main ici
- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `next_post` · Post suivant de la série : nouveau parcours en mode `full`
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours
