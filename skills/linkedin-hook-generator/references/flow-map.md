# Flow map: linkedin-hook-generator

Generated from `scripts/flow.json` and the shared `references/process.md` (do not edit by hand). Read it to see where you are and what can come next. `scripts/flow.py` stays the authority: it refuses a step out of order and an undeclared choice.

## Where this skill sits

Next steps of the other skills that lead here: none.
Next steps from here: `linkedin-comment-writer` (Premier commentaire (Comment Writer)), `linkedin-post-analyzer` (Analyse officielle (Post Analyzer)), `linkedin-preferences` (Retenir une préférence (Préférences)), `linkedin-post-writer`.

Legend (French, as shown to the author): Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `full` · accroches (14 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Hook Generator · full" as skill {
        state "1. lecture" as s_read
        state "2. force du post" as s_strength
        state "👤 3. post faible" as s_weak
        state "👤 4. réglages" as s_settings
        state "5. génération" as s_generate
        state "6. contrôle" as s_check
        state "7. relecture" as s_review
        state "👤 8. choix" as s_choice
        state "👤 9. utilisation" as s_use
        state "10. greffe" as s_graft
        state "👤 11. validation" as s_graft_ok
        state "👤 12. enregistrement" as s_save
        state "👤 13. image" as s_image
        state "👤 14. suite" as s_next
        [*] --> s_read
        s_read --> s_strength
        s_strength --> s_weak
        s_weak --> s_settings
        s_settings --> s_generate
        s_generate --> s_check
        s_check --> s_review
        s_review --> s_choice
        s_choice --> s_use
        s_use --> s_graft
        s_graft --> s_graft_ok
        s_graft_ok --> s_save
        s_save --> s_image
        s_image --> s_next
        s_choice --> s_settings : boucle
        s_choice --> s_generate : boucle
        s_use --> s_choice : boucle
        s_graft_ok --> s_choice : boucle
        s_graft_ok --> s_graft : boucle
        s_save --> s_choice : boucle
        s_save --> s_graft : boucle
        s_image --> s_choice : boucle
        s_image --> s_graft : boucle
        s_next --> s_choice : boucle
        s_next --> s_graft : boucle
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
    suite --> skill : D'autres accroches (retour à 8. choix)
    suite --> skill : Changer l'accroche greffée (retour à 10. greffe)
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_weak,s_save,s_image optional
```

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `analyze` · Analyse officielle (Post Analyzer) : passe la main à `linkedin-post-analyzer` (routed), qui rend la main ici
- `other` · D'autres accroches : retour à l'étape `choice`
- `graft` · Changer l'accroche greffée : retour à l'étape `graft`
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours
