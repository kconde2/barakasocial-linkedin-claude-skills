# Flow map: linkedin-post-analyzer

Generated from `scripts/flow.json` and the shared `references/process.md` (do not edit by hand). Read it to see where you are and what can come next. `scripts/flow.py` stays the authority: it refuses a step out of order and an undeclared choice.

## Where this skill sits

Next steps of the other skills that lead here: `linkedin-post-writer`, `linkedin-post-writer-sales`, `linkedin-post-writer-from-image`, `linkedin-hook-generator`, `linkedin-takeaway-line`, `linkedin-post-compare-top`.
Next steps from here: `linkedin-comment-writer` (Premier commentaire (Comment Writer)), `linkedin-image-finder` (Image (Image Finder)), `linkedin-post-writer` (Correction ou reprise (Post Writer)), `linkedin-takeaway-line` (Phrase à emporter (Takeaway Line)), `linkedin-post-compare-top` (Comparer à mes meilleurs posts (Post Compare Top)), `linkedin-preferences` (Retenir une préférence (Préférences)).

Legend (French, as shown to the author): Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `ask` · choix du mode (invocation nue) (1 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Analyzer · ask" as skill {
        state "👤 1. portée" as s_scope
        [*] --> s_scope
        s_scope --> [*]
    }
    [*] --> skill
    skill --> [*]
```

## Mode `analyze` · analyser seulement (11 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Analyzer · analyze" as skill {
        state "👤 1. portée" as s_scope
        state "2. connexion" as s_connect
        state "3. texte" as s_input
        state "4. critères" as s_criteria
        state "5. évaluation" as s_evaluate
        state "6. calcul" as s_preview
        state "7. pourquoi et qui agit" as s_signals
        state "8. rendu" as s_report
        state "👤 9. brouillon" as s_draft
        state "👤 10. image" as s_image
        state "👤 11. suite" as s_next
        [*] --> s_scope
        s_scope --> s_connect
        s_connect --> s_input
        s_input --> s_criteria
        s_criteria --> s_evaluate
        s_evaluate --> s_preview
        s_preview --> s_signals
        s_signals --> s_report
        s_report --> s_draft
        s_draft --> s_image
        s_image --> s_next
        s_draft --> s_input : boucle
        s_next --> s_draft : boucle
        s_next --> s_input : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Comment Writer · routed" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    k_comment_writer --> suite : retour
    state "Image Finder · routed" as k_image_finder
    suite --> k_image_finder : Image (Image Finder)
    k_image_finder --> suite : retour
    suite --> skill : Enregistrer quand même (retour à 9. brouillon)
    state "Post Writer" as k_post_writer
    suite --> k_post_writer : Correction ou reprise (Post Writer)
    state "Takeaway Line · routed" as k_takeaway_line
    suite --> k_takeaway_line : Phrase à emporter (Takeaway Line)
    k_takeaway_line --> suite : retour
    state "Post Compare Top · routed" as k_post_compare_top
    suite --> k_post_compare_top : Comparer à mes meilleurs posts (Post Compare Top)
    k_post_compare_top --> suite : retour
    suite --> skill : Réanalyser une version révisée (retour à 3. texte)
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_draft,s_image optional
```

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `image` · Image (Image Finder) : passe la main à `linkedin-image-finder` (routed), qui rend la main ici
- `save` · Enregistrer quand même : retour à l'étape `draft`
- `fix` · Correction ou reprise (Post Writer) : passe la main à `linkedin-post-writer`
- `takeaway` · Phrase à emporter (Takeaway Line) : passe la main à `linkedin-takeaway-line` (routed), qui rend la main ici
- `compare` · Comparer à mes meilleurs posts (Post Compare Top) : passe la main à `linkedin-post-compare-top` (routed), qui rend la main ici
- `reanalyze` · Réanalyser une version révisée : retour à l'étape `input`
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours

## Mode `correct` · analyser et corriger (14 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Analyzer · correct" as skill {
        state "👤 1. portée" as s_scope
        state "2. connexion" as s_connect
        state "3. texte" as s_input
        state "4. critères" as s_criteria
        state "5. évaluation" as s_evaluate
        state "6. calcul" as s_preview
        state "7. pourquoi et qui agit" as s_signals
        state "8. corrections" as s_correct
        state "9. contrôle" as s_check
        state "10. relecture" as s_review
        state "11. rendu" as s_report
        state "👤 12. brouillon" as s_draft
        state "👤 13. image" as s_image
        state "👤 14. suite" as s_next
        [*] --> s_scope
        s_scope --> s_connect
        s_connect --> s_input
        s_input --> s_criteria
        s_criteria --> s_evaluate
        s_evaluate --> s_preview
        s_preview --> s_signals
        s_signals --> s_correct
        s_correct --> s_check
        s_check --> s_review
        s_review --> s_report
        s_report --> s_draft
        s_draft --> s_image
        s_image --> s_next
        s_draft --> s_correct : boucle
        s_draft --> s_input : boucle
        s_next --> s_draft : boucle
        s_next --> s_correct : boucle
        s_next --> s_input : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Comment Writer · routed" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    k_comment_writer --> suite : retour
    state "Image Finder · routed" as k_image_finder
    suite --> k_image_finder : Image (Image Finder)
    k_image_finder --> suite : retour
    suite --> skill : Enregistrer quand même (retour à 12. brouillon)
    state "Post Writer" as k_post_writer
    suite --> k_post_writer : Correction ou reprise (Post Writer)
    state "Takeaway Line · routed" as k_takeaway_line
    suite --> k_takeaway_line : Phrase à emporter (Takeaway Line)
    k_takeaway_line --> suite : retour
    state "Post Compare Top · routed" as k_post_compare_top
    suite --> k_post_compare_top : Comparer à mes meilleurs posts (Post Compare Top)
    k_post_compare_top --> suite : retour
    suite --> skill : Un autre tour de corrections (retour à 8. corrections)
    suite --> skill : Réanalyser une version révisée (retour à 3. texte)
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_draft,s_image optional
```

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `image` · Image (Image Finder) : passe la main à `linkedin-image-finder` (routed), qui rend la main ici
- `save` · Enregistrer quand même : retour à l'étape `draft`
- `fix` · Correction ou reprise (Post Writer) : passe la main à `linkedin-post-writer`
- `takeaway` · Phrase à emporter (Takeaway Line) : passe la main à `linkedin-takeaway-line` (routed), qui rend la main ici
- `compare` · Comparer à mes meilleurs posts (Post Compare Top) : passe la main à `linkedin-post-compare-top` (routed), qui rend la main ici
- `more_fixes` · Un autre tour de corrections : retour à l'étape `correct`
- `reanalyze` · Réanalyser une version révisée : retour à l'étape `input`
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours

## Mode `save` · enregistrer le diagnostic (11 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Analyzer · save" as skill {
        state "👤 1. portée" as s_scope
        state "2. connexion" as s_connect
        state "3. texte" as s_input
        state "4. critères" as s_criteria
        state "5. évaluation" as s_evaluate
        state "👤 6. enregistrement du diagnostic" as s_submit
        state "7. pourquoi et qui agit" as s_signals
        state "8. rendu" as s_report
        state "👤 9. brouillon" as s_draft
        state "👤 10. image" as s_image
        state "👤 11. suite" as s_next
        [*] --> s_scope
        s_scope --> s_connect
        s_connect --> s_input
        s_input --> s_criteria
        s_criteria --> s_evaluate
        s_evaluate --> s_submit
        s_submit --> s_signals
        s_signals --> s_report
        s_report --> s_draft
        s_draft --> s_image
        s_image --> s_next
        s_draft --> s_input : boucle
        s_next --> s_draft : boucle
        s_next --> s_input : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Comment Writer · routed" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    k_comment_writer --> suite : retour
    state "Image Finder · routed" as k_image_finder
    suite --> k_image_finder : Image (Image Finder)
    k_image_finder --> suite : retour
    suite --> skill : Enregistrer quand même (retour à 9. brouillon)
    state "Post Writer" as k_post_writer
    suite --> k_post_writer : Correction ou reprise (Post Writer)
    state "Takeaway Line · routed" as k_takeaway_line
    suite --> k_takeaway_line : Phrase à emporter (Takeaway Line)
    k_takeaway_line --> suite : retour
    state "Post Compare Top · routed" as k_post_compare_top
    suite --> k_post_compare_top : Comparer à mes meilleurs posts (Post Compare Top)
    k_post_compare_top --> suite : retour
    suite --> skill : Réanalyser une version révisée (retour à 3. texte)
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_submit,s_draft,s_image optional
```

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `image` · Image (Image Finder) : passe la main à `linkedin-image-finder` (routed), qui rend la main ici
- `save` · Enregistrer quand même : retour à l'étape `draft`
- `fix` · Correction ou reprise (Post Writer) : passe la main à `linkedin-post-writer`
- `takeaway` · Phrase à emporter (Takeaway Line) : passe la main à `linkedin-takeaway-line` (routed), qui rend la main ici
- `compare` · Comparer à mes meilleurs posts (Post Compare Top) : passe la main à `linkedin-post-compare-top` (routed), qui rend la main ici
- `reanalyze` · Réanalyser une version révisée : retour à l'étape `input`
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours

## Mode `read` · lire un diagnostic existant (7 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Analyzer · read" as skill {
        state "👤 1. portée" as s_scope
        state "2. connexion" as s_connect
        state "3. lecture du diagnostic" as s_read
        state "4. rendu" as s_report
        state "👤 5. brouillon" as s_draft
        state "👤 6. image" as s_image
        state "👤 7. suite" as s_next
        [*] --> s_scope
        s_scope --> s_connect
        s_connect --> s_read
        s_read --> s_report
        s_report --> s_draft
        s_draft --> s_image
        s_image --> s_next
        s_next --> s_draft : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Comment Writer · routed" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    k_comment_writer --> suite : retour
    state "Image Finder · routed" as k_image_finder
    suite --> k_image_finder : Image (Image Finder)
    k_image_finder --> suite : retour
    suite --> skill : Enregistrer quand même (retour à 5. brouillon)
    state "Post Writer" as k_post_writer
    suite --> k_post_writer : Correction ou reprise (Post Writer)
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
    class s_draft,s_image optional
```

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `image` · Image (Image Finder) : passe la main à `linkedin-image-finder` (routed), qui rend la main ici
- `save` · Enregistrer quand même : retour à l'étape `draft`
- `fix` · Correction ou reprise (Post Writer) : passe la main à `linkedin-post-writer`
- `takeaway` · Phrase à emporter (Takeaway Line) : passe la main à `linkedin-takeaway-line` (routed), qui rend la main ici
- `compare` · Comparer à mes meilleurs posts (Post Compare Top) : passe la main à `linkedin-post-compare-top` (routed), qui rend la main ici
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours

## Mode `routed` · analyse appelée par un autre skill (retour à l'appelant) (9 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Analyzer · routed" as skill {
        state "👤 1. portée" as s_scope
        state "2. connexion" as s_connect
        state "3. texte" as s_input
        state "4. critères" as s_criteria
        state "5. évaluation" as s_evaluate
        state "6. calcul" as s_preview
        state "7. pourquoi et qui agit" as s_signals
        state "8. rendu" as s_report
        state "9. retour" as s_handback
        [*] --> s_scope
        s_scope --> s_connect
        s_connect --> s_input
        s_input --> s_criteria
        s_criteria --> s_evaluate
        s_evaluate --> s_preview
        s_preview --> s_signals
        s_signals --> s_report
        s_report --> s_handback
        s_handback --> [*]
    }
    [*] --> skill
    skill --> [*]
```

## Mode `routed_correct` · analyse et corrections appelées par un autre skill (retour à l'appelant) (12 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Analyzer · routed_correct" as skill {
        state "👤 1. portée" as s_scope
        state "2. connexion" as s_connect
        state "3. texte" as s_input
        state "4. critères" as s_criteria
        state "5. évaluation" as s_evaluate
        state "6. calcul" as s_preview
        state "7. pourquoi et qui agit" as s_signals
        state "8. corrections" as s_correct
        state "9. contrôle" as s_check
        state "10. relecture" as s_review
        state "11. rendu" as s_report
        state "12. retour" as s_handback
        [*] --> s_scope
        s_scope --> s_connect
        s_connect --> s_input
        s_input --> s_criteria
        s_criteria --> s_evaluate
        s_evaluate --> s_preview
        s_preview --> s_signals
        s_signals --> s_correct
        s_correct --> s_check
        s_check --> s_review
        s_review --> s_report
        s_report --> s_handback
        s_handback --> [*]
    }
    [*] --> skill
    skill --> [*]
```
