# Flow map: linkedin-angle-finder

Generated from `scripts/flow.json` and the shared `references/process.md` (do not edit by hand). Read it to see where you are and what can come next. `scripts/flow.py` stays the authority: it refuses a step out of order and an undeclared choice.

## Where this skill sits

Next steps of the other skills that lead here: `linkedin-topic-finder`, `linkedin-post-writer`.
Next steps from here: `linkedin-post-writer` (Écrire cet angle (Post Writer)), `linkedin-post-writer-sales` (Écrire cet angle de vente (Post Writer Sales)), `linkedin-topic-finder` (Trouver d'autres sujets (Topic Finder)).

Legend (French, as shown to the author): Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `direct` · angles d'une matière (8 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Angle Finder · direct" as skill {
        state "1. matière" as s_read
        state "2. angles" as s_angles
        state "3. tri" as s_sort
        state "👤 4. choix de l'angle" as s_choice
        state "👤 5. fait manquant" as s_unlock
        state "👤 6. position de l'auteur" as s_position
        state "7. fiche de l'angle" as s_brief
        state "👤 8. suite" as s_next
        [*] --> s_read
        s_read --> s_angles
        s_angles --> s_sort
        s_sort --> s_choice
        s_choice --> s_unlock
        s_unlock --> s_position
        s_position --> s_brief
        s_brief --> s_next
        s_choice --> s_angles : boucle
        s_unlock --> s_choice : boucle
        s_position --> s_choice : boucle
        s_brief --> s_choice : boucle
        s_next --> s_choice : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Post Writer" as k_post_writer
    suite --> k_post_writer : Écrire cet angle (Post Writer)
    state "Post Writer Sales" as k_post_writer_sales
    suite --> k_post_writer_sales : Écrire cet angle de vente (Post Writer Sales)
    suite --> skill : Choisir un autre angle (retour à 4. choix de l'angle)
    state "Topic Finder" as k_topic_finder
    suite --> k_topic_finder : Trouver d'autres sujets (Topic Finder)
    suite --> [*] : Arrêter ici
    class s_unlock,s_position optional
```

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `write` · Écrire cet angle (Post Writer) : passe la main à `linkedin-post-writer`
- `sales` · Écrire cet angle de vente (Post Writer Sales) : passe la main à `linkedin-post-writer-sales`
- `other` · Choisir un autre angle : retour à l'étape `choice`
- `topics` · Trouver d'autres sujets (Topic Finder) : passe la main à `linkedin-topic-finder`
- `stop` · Arrêter ici : fin du parcours

## Mode `routed` · angles appelés par un autre skill (retour à l'appelant) (8 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Angle Finder · routed" as skill {
        state "1. matière" as s_read
        state "2. angles" as s_angles
        state "3. tri" as s_sort
        state "👤 4. choix de l'angle" as s_choice
        state "👤 5. fait manquant" as s_unlock
        state "👤 6. position de l'auteur" as s_position
        state "7. fiche de l'angle" as s_brief
        state "8. retour" as s_handback
        [*] --> s_read
        s_read --> s_angles
        s_angles --> s_sort
        s_sort --> s_choice
        s_choice --> s_unlock
        s_unlock --> s_position
        s_position --> s_brief
        s_brief --> s_handback
        s_choice --> s_angles : boucle
        s_unlock --> s_choice : boucle
        s_position --> s_choice : boucle
        s_brief --> s_choice : boucle
        s_handback --> [*]
    }
    [*] --> skill
    skill --> [*]
    class s_unlock,s_position optional
```
