# Flow map: linkedin-takeaway-line

Generated from `scripts/flow.json` and the shared `references/process.md` (do not edit by hand). Read it to see where you are and what can come next. `scripts/flow.py` stays the authority: it refuses a step out of order and an undeclared choice.

## Where this skill sits

Next steps of the other skills that lead here: `linkedin-post-writer`, `linkedin-post-writer-from-image`, `linkedin-post-analyzer`.
Next steps from here: `linkedin-comment-writer` (Premier commentaire (Comment Writer)), `linkedin-post-analyzer` (Analyse officielle (Post Analyzer)), `linkedin-post-writer` (Reprendre le post (Post Writer)), `linkedin-preferences` (Retenir une préférence (Préférences)).

Legend (French, as shown to the author): Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `full` · phrase à emporter (10 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Takeaway Line · full" as skill {
        state "1. lecture" as s_read
        state "2. lignes existantes" as s_find
        state "3. verdict" as s_verdict
        state "4. candidates" as s_candidates
        state "5. contrôle" as s_check
        state "6. relecture" as s_review
        state "👤 7. choix" as s_choice
        state "👤 8. enregistrement" as s_save
        state "👤 9. image" as s_image
        state "👤 10. suite" as s_next
        [*] --> s_read
        s_read --> s_find
        s_find --> s_verdict
        s_verdict --> s_candidates
        s_candidates --> s_check
        s_check --> s_review
        s_review --> s_choice
        s_choice --> s_save
        s_save --> s_image
        s_image --> s_next
        s_choice --> s_candidates : boucle
        s_save --> s_choice : boucle
        s_save --> s_candidates : boucle
        s_image --> s_choice : boucle
        s_image --> s_candidates : boucle
        s_next --> s_choice : boucle
        s_next --> s_candidates : boucle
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
    state "Post Writer" as k_post_writer
    suite --> k_post_writer : Reprendre le post (Post Writer)
    suite --> skill : Choisir une autre phrase (retour à 7. choix)
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_save optional
```

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `analyze` · Analyse officielle (Post Analyzer) : passe la main à `linkedin-post-analyzer` (routed), qui rend la main ici
- `rework` · Reprendre le post (Post Writer) : passe la main à `linkedin-post-writer`
- `other` · Choisir une autre phrase : retour à l'étape `choice`
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours

## Mode `routed` · phrase à emporter appelée par un autre skill (retour à l'appelant) (8 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Takeaway Line · routed" as skill {
        state "1. lecture" as s_read
        state "2. lignes existantes" as s_find
        state "3. verdict" as s_verdict
        state "4. candidates" as s_candidates
        state "5. contrôle" as s_check
        state "6. relecture" as s_review
        state "👤 7. choix" as s_choice
        state "8. retour" as s_handback
        [*] --> s_read
        s_read --> s_find
        s_find --> s_verdict
        s_verdict --> s_candidates
        s_candidates --> s_check
        s_check --> s_review
        s_review --> s_choice
        s_choice --> s_handback
        s_choice --> s_candidates : boucle
        s_handback --> [*]
    }
    [*] --> skill
    skill --> [*]
```
