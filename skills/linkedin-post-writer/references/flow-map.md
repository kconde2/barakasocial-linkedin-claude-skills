# Flow map: linkedin-post-writer

Generated from `scripts/flow.json` and the shared `references/process.md` (do not edit by hand). Read it to see where you are and what can come next. `scripts/flow.py` stays the authority: it refuses a step out of order and an undeclared choice.

## Where this skill sits

Next steps of the other skills that lead here: `linkedin-onboarding`, `linkedin-topic-finder`, `linkedin-angle-finder`, `linkedin-hook-generator`, `linkedin-takeaway-line`, `linkedin-post-analyzer`, `linkedin-post-compare-top`, `linkedin-image-finder`, `linkedin-performance-review`, `linkedin-profile-optimizer`, `linkedin-preferences`.
Next steps from here: `linkedin-comment-writer` (Premier commentaire (Comment Writer)), `linkedin-post-analyzer` (Analyse officielle (Post Analyzer)), `linkedin-takeaway-line` (Phrase à emporter (Takeaway Line)), `linkedin-post-compare-top` (Comparer à mes meilleurs posts (Post Compare Top)), `linkedin-preferences` (Retenir une préférence (Préférences)), `linkedin-angle-finder`, `linkedin-post-writer-sales`, `linkedin-post-writer-from-image`, `linkedin-image-finder`.

Legend (French, as shown to the author): Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `verdict` · verdict sur un post écrit (6 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Writer · verdict" as skill {
        state "1. lecture" as s_read
        state "2. verdict" as s_verdict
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
    state "Comment Writer · routed" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    k_comment_writer --> suite : retour
    state "Post Analyzer · routed" as k_post_analyzer
    suite --> k_post_analyzer : Analyse officielle (Post Analyzer)
    k_post_analyzer --> suite : retour
    state "Takeaway Line · routed" as k_takeaway_line
    suite --> k_takeaway_line : Phrase à emporter (Takeaway Line)
    k_takeaway_line --> suite : retour
    state "Post Compare Top · routed" as k_post_compare_top
    suite --> k_post_compare_top : Comparer à mes meilleurs posts (Post Compare Top)
    k_post_compare_top --> suite : retour
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_save optional
```

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `analyze` · Analyse officielle (Post Analyzer) : passe la main à `linkedin-post-analyzer` (routed), qui rend la main ici
- `takeaway` · Phrase à emporter (Takeaway Line) : passe la main à `linkedin-takeaway-line` (routed), qui rend la main ici
- `compare` · Comparer à mes meilleurs posts (Post Compare Top) : passe la main à `linkedin-post-compare-top` (routed), qui rend la main ici
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours

## Mode `fix` · correction ciblée (7 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Writer · fix" as skill {
        state "👤 1. correction ciblée" as s_fix
        state "2. contrôle" as s_check
        state "3. relecture" as s_review
        state "👤 4. avant l'enregistrement" as s_finish
        state "👤 5. enregistrement" as s_save
        state "👤 6. image" as s_image
        state "👤 7. suite" as s_next
        [*] --> s_fix
        s_fix --> s_check
        s_check --> s_review
        s_review --> s_finish
        s_finish --> s_save
        s_save --> s_image
        s_image --> s_next
        s_finish --> s_fix : boucle
        s_save --> s_finish : boucle
        s_save --> s_fix : boucle
        s_image --> s_finish : boucle
        s_image --> s_fix : boucle
        s_next --> s_finish : boucle
        s_next --> s_fix : boucle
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
    state "Post Compare Top · routed" as k_post_compare_top
    suite --> k_post_compare_top : Comparer à mes meilleurs posts (Post Compare Top)
    k_post_compare_top --> suite : retour
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_finish,s_save optional
```

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `analyze` · Analyse officielle (Post Analyzer) : passe la main à `linkedin-post-analyzer` (routed), qui rend la main ici
- `takeaway` · Phrase à emporter (Takeaway Line) : passe la main à `linkedin-takeaway-line` (routed), qui rend la main ici
- `compare` · Comparer à mes meilleurs posts (Post Compare Top) : passe la main à `linkedin-post-compare-top` (routed), qui rend la main ici
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours

## Mode `refine` · affinage du texte de l'auteur (9 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Writer · refine" as skill {
        state "1. lecture" as s_read
        state "2. pourquoi" as s_why
        state "3. affinage" as s_refine
        state "4. contrôle" as s_check
        state "5. relecture" as s_review
        state "👤 6. avant l'enregistrement" as s_finish
        state "👤 7. enregistrement" as s_save
        state "👤 8. image" as s_image
        state "👤 9. suite" as s_next
        [*] --> s_read
        s_read --> s_why
        s_why --> s_refine
        s_refine --> s_check
        s_check --> s_review
        s_review --> s_finish
        s_finish --> s_save
        s_save --> s_image
        s_image --> s_next
        s_finish --> s_refine : boucle
        s_finish --> s_why : boucle
        s_save --> s_finish : boucle
        s_save --> s_refine : boucle
        s_image --> s_finish : boucle
        s_image --> s_refine : boucle
        s_next --> s_finish : boucle
        s_next --> s_refine : boucle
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
    state "Post Compare Top · routed" as k_post_compare_top
    suite --> k_post_compare_top : Comparer à mes meilleurs posts (Post Compare Top)
    k_post_compare_top --> suite : retour
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_why,s_finish,s_save optional
```

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `analyze` · Analyse officielle (Post Analyzer) : passe la main à `linkedin-post-analyzer` (routed), qui rend la main ici
- `takeaway` · Phrase à emporter (Takeaway Line) : passe la main à `linkedin-takeaway-line` (routed), qui rend la main ici
- `compare` · Comparer à mes meilleurs posts (Post Compare Top) : passe la main à `linkedin-post-compare-top` (routed), qui rend la main ici
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours

## Mode `full` · parcours complet (17 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Writer · full" as skill {
        state "1. type de post" as s_type
        state "2. pourquoi" as s_why
        state "👤 3. sources externes" as s_sources
        state "📌 4. matière" as s_material
        state "👤 5. angle" as s_angle
        state "👤 6. histoire" as s_story
        state "👤 7. forme" as s_form
        state "👤 8. un post ou des versions" as s_count
        state "9. fiche" as s_brief
        state "10. écriture" as s_versions
        state "11. contrôle" as s_check
        state "12. relecture" as s_review
        state "👤 13. choix" as s_choice
        state "👤 14. avant l'enregistrement" as s_finish
        state "👤 15. enregistrement" as s_save
        state "👤 16. image" as s_image
        state "👤 17. suite" as s_next
        [*] --> s_type
        s_type --> s_why
        s_why --> s_sources
        s_sources --> s_material
        s_material --> s_angle
        s_angle --> s_story
        s_story --> s_form
        s_form --> s_count
        s_count --> s_brief
        s_brief --> s_versions
        s_versions --> s_check
        s_check --> s_review
        s_review --> s_choice
        s_choice --> s_finish
        s_finish --> s_save
        s_save --> s_image
        s_image --> s_next
        s_material --> s_sources : boucle
        s_story --> s_angle : boucle
        s_form --> s_story : boucle
        s_form --> s_angle : boucle
        s_count --> s_form : boucle
        s_count --> s_story : boucle
        s_count --> s_angle : boucle
        s_choice --> s_versions : boucle
        s_choice --> s_brief : boucle
        s_choice --> s_count : boucle
        s_choice --> s_form : boucle
        s_choice --> s_story : boucle
        s_choice --> s_angle : boucle
        s_choice --> s_material : boucle
        s_choice --> s_sources : boucle
        s_finish --> s_choice : boucle
        s_finish --> s_versions : boucle
        s_save --> s_finish : boucle
        s_save --> s_choice : boucle
        s_save --> s_versions : boucle
        s_image --> s_finish : boucle
        s_image --> s_choice : boucle
        s_image --> s_versions : boucle
        s_next --> s_finish : boucle
        s_next --> s_choice : boucle
        s_next --> s_versions : boucle
        s_next --> s_form : boucle
        s_next --> s_story : boucle
        s_next --> s_angle : boucle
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
    state "Post Compare Top · routed" as k_post_compare_top
    suite --> k_post_compare_top : Comparer à mes meilleurs posts (Post Compare Top)
    k_post_compare_top --> suite : retour
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_why,s_sources,s_angle,s_story,s_form,s_finish,s_save optional
```

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `analyze` · Analyse officielle (Post Analyzer) : passe la main à `linkedin-post-analyzer` (routed), qui rend la main ici
- `takeaway` · Phrase à emporter (Takeaway Line) : passe la main à `linkedin-takeaway-line` (routed), qui rend la main ici
- `compare` · Comparer à mes meilleurs posts (Post Compare Top) : passe la main à `linkedin-post-compare-top` (routed), qui rend la main ici
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours

## Mode `compose` · rédaction directe (7 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Writer · compose" as skill {
        state "1. sujet et intention" as s_discover
        state "2. rédaction" as s_draft
        state "3. contrôle" as s_check
        state "👤 4. avant l'enregistrement" as s_finish
        state "👤 5. enregistrement" as s_save
        state "👤 6. image" as s_image
        state "👤 7. suite" as s_next
        [*] --> s_discover
        s_discover --> s_draft
        s_draft --> s_check
        s_check --> s_finish
        s_finish --> s_save
        s_save --> s_image
        s_image --> s_next
        s_finish --> s_draft : boucle
        s_finish --> s_discover : boucle
        s_save --> s_finish : boucle
        s_save --> s_draft : boucle
        s_save --> s_discover : boucle
        s_image --> s_finish : boucle
        s_image --> s_draft : boucle
        s_image --> s_discover : boucle
        s_next --> s_finish : boucle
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
    state "Post Compare Top · routed" as k_post_compare_top
    suite --> k_post_compare_top : Comparer à mes meilleurs posts (Post Compare Top)
    k_post_compare_top --> suite : retour
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_finish,s_save optional
```

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `analyze` · Analyse officielle (Post Analyzer) : passe la main à `linkedin-post-analyzer` (routed), qui rend la main ici
- `takeaway` · Phrase à emporter (Takeaway Line) : passe la main à `linkedin-takeaway-line` (routed), qui rend la main ici
- `compare` · Comparer à mes meilleurs posts (Post Compare Top) : passe la main à `linkedin-post-compare-top` (routed), qui rend la main ici
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours
