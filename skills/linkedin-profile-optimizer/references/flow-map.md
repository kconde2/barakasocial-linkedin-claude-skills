# Flow map: linkedin-profile-optimizer

Generated from `scripts/flow.json` and the shared `references/process.md` (do not edit by hand). Read it to see where you are and what can come next. `scripts/flow.py` stays the authority: it refuses a step out of order and an undeclared choice.

## Where this skill sits

Next steps of the other skills that lead here: none.
Next steps from here: `linkedin-topic-finder` (Trouver un sujet pour ce positionnement (Topic Finder)), `linkedin-post-writer` (Écrire un post (Post Writer)), `linkedin-preferences` (Retenir une préférence (Préférences)).

Legend (French, as shown to the author): Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `rewrite` · titre, À propos (et bannière) (16 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Profile Optimizer · rewrite" as skill {
        state "👤 1. éléments" as s_scope
        state "👤 2. objectif" as s_goal
        state "3. matière" as s_material
        state "4. diagnostic" as s_diagnosis
        state "👤 5. positionnement" as s_positioning
        state "6. propositions" as s_rewrite
        state "7. contrôle" as s_check
        state "8. relecture" as s_review
        state "👤 9. validation des textes" as s_validate
        state "10. texte de bannière" as s_banner_copy
        state "11. contrôle du texte de bannière" as s_banner_check
        state "12. relecture du texte de bannière" as s_banner_review
        state "13. bannière" as s_banner
        state "👤 14. validation de la bannière" as s_banner_ok
        state "15. livraison" as s_handoff
        state "👤 16. suite" as s_next
        [*] --> s_scope
        s_scope --> s_goal
        s_goal --> s_material
        s_material --> s_diagnosis
        s_diagnosis --> s_positioning
        s_positioning --> s_rewrite
        s_rewrite --> s_check
        s_check --> s_review
        s_review --> s_validate
        s_validate --> s_banner_copy
        s_banner_copy --> s_banner_check
        s_banner_check --> s_banner_review
        s_banner_review --> s_banner
        s_banner --> s_banner_ok
        s_banner_ok --> s_handoff
        s_handoff --> s_next
        s_validate --> s_rewrite : boucle
        s_validate --> s_positioning : boucle
        s_validate --> s_goal : boucle
        s_banner_ok --> s_banner : boucle
        s_banner_ok --> s_banner_copy : boucle
        s_next --> s_scope : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Topic Finder" as k_topic_finder
    suite --> k_topic_finder : Trouver un sujet pour ce positionnement (Topic Finder)
    state "Post Writer" as k_post_writer
    suite --> k_post_writer : Écrire un post (Post Writer)
    suite --> skill : Un autre élément du profil (retour à 1. éléments)
    suite --> skill : Réécrire un élément du profil (nouveau parcours rewrite)
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_goal,s_positioning,s_banner_copy,s_banner_check,s_banner_review,s_banner,s_banner_ok optional
```

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `topic` · Trouver un sujet pour ce positionnement (Topic Finder) : passe la main à `linkedin-topic-finder`
- `write` · Écrire un post (Post Writer) : passe la main à `linkedin-post-writer`
- `element` · Un autre élément du profil : retour à l'étape `scope`
- `rewrite` · Réécrire un élément du profil : nouveau parcours en mode `rewrite`
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours

## Mode `banner` · bannière seule (9 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Profile Optimizer · banner" as skill {
        state "👤 1. objectif" as s_goal
        state "2. matière" as s_material
        state "3. texte de bannière" as s_banner_copy
        state "4. contrôle du texte de bannière" as s_banner_check
        state "5. relecture du texte de bannière" as s_banner_review
        state "6. bannière" as s_banner
        state "👤 7. validation de la bannière" as s_banner_ok
        state "8. livraison" as s_handoff
        state "👤 9. suite" as s_next
        [*] --> s_goal
        s_goal --> s_material
        s_material --> s_banner_copy
        s_banner_copy --> s_banner_check
        s_banner_check --> s_banner_review
        s_banner_review --> s_banner
        s_banner --> s_banner_ok
        s_banner_ok --> s_handoff
        s_handoff --> s_next
        s_banner_ok --> s_banner : boucle
        s_banner_ok --> s_banner_copy : boucle
        s_banner_ok --> s_goal : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Topic Finder" as k_topic_finder
    suite --> k_topic_finder : Trouver un sujet pour ce positionnement (Topic Finder)
    state "Post Writer" as k_post_writer
    suite --> k_post_writer : Écrire un post (Post Writer)
    suite --> skill : Réécrire un élément du profil (nouveau parcours rewrite)
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_goal,s_banner_copy,s_banner_check,s_banner_review,s_banner,s_banner_ok optional
```

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `topic` · Trouver un sujet pour ce positionnement (Topic Finder) : passe la main à `linkedin-topic-finder`
- `write` · Écrire un post (Post Writer) : passe la main à `linkedin-post-writer`
- `rewrite` · Réécrire un élément du profil : nouveau parcours en mode `rewrite`
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours

## Mode `analysis` · analyse seule (5 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Profile Optimizer · analysis" as skill {
        state "👤 1. éléments" as s_scope
        state "👤 2. objectif" as s_goal
        state "3. matière" as s_material
        state "4. diagnostic" as s_diagnosis
        state "👤 5. suite" as s_next
        [*] --> s_scope
        s_scope --> s_goal
        s_goal --> s_material
        s_material --> s_diagnosis
        s_diagnosis --> s_next
        s_next --> s_scope : boucle
        s_next --> s_goal : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Topic Finder" as k_topic_finder
    suite --> k_topic_finder : Trouver un sujet pour ce positionnement (Topic Finder)
    state "Post Writer" as k_post_writer
    suite --> k_post_writer : Écrire un post (Post Writer)
    suite --> skill : Un autre élément du profil (retour à 1. éléments)
    suite --> skill : Réécrire un élément du profil (nouveau parcours rewrite)
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_goal optional
```

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `topic` · Trouver un sujet pour ce positionnement (Topic Finder) : passe la main à `linkedin-topic-finder`
- `write` · Écrire un post (Post Writer) : passe la main à `linkedin-post-writer`
- `element` · Un autre élément du profil : retour à l'étape `scope`
- `rewrite` · Réécrire un élément du profil : nouveau parcours en mode `rewrite`
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours
