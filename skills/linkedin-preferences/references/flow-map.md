# Flow map: linkedin-preferences

Generated from `scripts/flow.json` and the shared `references/process.md` (do not edit by hand). Read it to see where you are and what can come next. `scripts/flow.py` stays the authority: it refuses a step out of order and an undeclared choice.

## Where this skill sits

Next steps of the other skills that lead here: `linkedin-post-writer`, `linkedin-post-writer-sales`, `linkedin-post-writer-from-image`, `linkedin-hook-generator`, `linkedin-takeaway-line`, `linkedin-post-analyzer`, `linkedin-post-compare-top`, `linkedin-profile-optimizer`.
Next steps from here: `linkedin-post-writer` (Appliquer au post en cours (Post Writer)).

Legend (French, as shown to the author): Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `direct` · préférences relevées ou gérées à la demande de l'auteur (7 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Preferences · direct" as skill {
        state "1. lecture" as s_read
        state "2. relevé" as s_collect
        state "3. contrôle" as s_check
        state "4. proposition" as s_propose
        state "👤 5. décision" as s_decision
        state "6. écriture" as s_write
        state "👤 7. suite" as s_next
        [*] --> s_read
        s_read --> s_collect
        s_collect --> s_check
        s_check --> s_propose
        s_propose --> s_decision
        s_decision --> s_write
        s_write --> s_next
        s_decision --> s_collect : boucle
        s_next --> s_collect : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Post Writer · refine" as k_post_writer
    suite --> k_post_writer : Appliquer au post en cours (Post Writer)
    suite --> skill : Une autre préférence (retour à 2. relevé)
    suite --> [*] : Arrêter ici
```

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `apply` · Appliquer au post en cours (Post Writer) : passe la main à `linkedin-post-writer` (refine)
- `more` · Une autre préférence : retour à l'étape `collect`
- `stop` · Arrêter ici : fin du parcours

## Mode `routed` · préférence repérée par un autre skill (retour à l'appelant) (7 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Preferences · routed" as skill {
        state "1. lecture" as s_read
        state "2. relevé" as s_collect
        state "3. contrôle" as s_check
        state "4. proposition" as s_propose
        state "👤 5. décision" as s_decision
        state "6. écriture" as s_write
        state "7. retour" as s_handback
        [*] --> s_read
        s_read --> s_collect
        s_collect --> s_check
        s_check --> s_propose
        s_propose --> s_decision
        s_decision --> s_write
        s_write --> s_handback
        s_decision --> s_collect : boucle
        s_handback --> [*]
    }
    [*] --> skill
    skill --> [*]
```
