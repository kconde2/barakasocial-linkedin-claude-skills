# Flow map: linkedin-post-compare-top

Generated from `scripts/flow.json` and the shared `references/process.md` (do not edit by hand). Read it to see where you are and what can come next. `scripts/flow.py` stays the authority: it refuses a step out of order and an undeclared choice.

## Where this skill sits

Next steps of the other skills that lead here: `linkedin-post-writer`, `linkedin-post-analyzer`.
Next steps from here: `linkedin-post-writer` (Appliquer la correction (Post Writer)), `linkedin-post-analyzer` (Analyse officielle (Post Analyzer)), `linkedin-preferences` (Retenir une préférence (Préférences)).

Legend (French, as shown to the author): Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `direct` · brouillon comparé à mes meilleurs posts (7 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Compare Top · direct" as skill {
        state "1. post" as s_read
        state "2. famille" as s_family
        state "3. références" as s_references
        state "4. playbook" as s_playbook
        state "5. tableaux" as s_tables
        state "6. verdict" as s_verdict
        state "👤 7. suite" as s_next
        [*] --> s_read
        s_read --> s_family
        s_family --> s_references
        s_references --> s_playbook
        s_playbook --> s_tables
        s_tables --> s_verdict
        s_verdict --> s_next
        s_next --> s_verdict : boucle
        s_next --> s_read : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Post Writer · fix, ou refine pour le texte de l'auteur" as k_post_writer
    suite --> k_post_writer : Appliquer la correction (Post Writer)
    suite --> skill : Donner le fait manquant (retour à 6. verdict)
    state "Post Analyzer · routed" as k_post_analyzer
    suite --> k_post_analyzer : Analyse officielle (Post Analyzer)
    k_post_analyzer --> suite : retour
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_references,s_playbook optional
```

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `apply` · Appliquer la correction (Post Writer) : passe la main à `linkedin-post-writer` (fix, ou refine pour le texte de l'auteur)
- `fact` · Donner le fait manquant : retour à l'étape `verdict`
- `analyze` · Analyse officielle (Post Analyzer) : passe la main à `linkedin-post-analyzer` (routed), qui rend la main ici
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours

## Mode `routed` · comparaison appelée par un autre skill (retour à l'appelant) (7 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Compare Top · routed" as skill {
        state "1. post" as s_read
        state "2. famille" as s_family
        state "3. références" as s_references
        state "4. playbook" as s_playbook
        state "5. tableaux" as s_tables
        state "6. verdict" as s_verdict
        state "7. retour" as s_handback
        [*] --> s_read
        s_read --> s_family
        s_family --> s_references
        s_references --> s_playbook
        s_playbook --> s_tables
        s_tables --> s_verdict
        s_verdict --> s_handback
        s_handback --> [*]
    }
    [*] --> skill
    skill --> [*]
    class s_references,s_playbook optional
```
