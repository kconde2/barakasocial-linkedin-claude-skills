# Flow map: linkedin-onboarding

Generated from `scripts/flow.json` and the shared `references/process.md` (do not edit by hand). Read it to see where you are and what can come next. `scripts/flow.py` stays the authority: it refuses a step out of order and an undeclared choice.

## Where this skill sits

Next steps of the other skills that lead here: none.
Next steps from here: `linkedin-topic-finder` (Trouver un sujet (Topic Finder)), `linkedin-post-writer` (Écrire un post (Post Writer)).

Legend (French, as shown to the author): Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `full` · onboarding complet (10 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Onboarding · full" as skill {
        state "1. état" as s_status
        state "👤 2. objectifs" as s_objectives
        state "👤 3. section" as s_choose
        state "👤 4. accord de lecture" as s_consent_read
        state "5. pré-remplissage" as s_prefill
        state "👤 6. questions" as s_questions
        state "7. aperçu" as s_preview
        state "👤 8. écriture" as s_write
        state "9. compte rendu" as s_report
        state "👤 10. suite" as s_next
        [*] --> s_status
        s_status --> s_objectives
        s_objectives --> s_choose
        s_choose --> s_consent_read
        s_consent_read --> s_prefill
        s_prefill --> s_questions
        s_questions --> s_preview
        s_preview --> s_write
        s_write --> s_report
        s_report --> s_next
        s_write --> s_questions : boucle
        s_write --> s_preview : boucle
        s_next --> s_choose : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    suite --> skill : Une autre section manquante (retour à 3. section)
    state "Topic Finder" as k_topic_finder
    suite --> k_topic_finder : Trouver un sujet (Topic Finder)
    state "Post Writer" as k_post_writer
    suite --> k_post_writer : Écrire un post (Post Writer)
    suite --> [*] : Arrêter ici
    class s_objectives,s_consent_read,s_write optional
```

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `section` · Une autre section manquante : retour à l'étape `choose`
- `topic` · Trouver un sujet (Topic Finder) : passe la main à `linkedin-topic-finder`
- `write` · Écrire un post (Post Writer) : passe la main à `linkedin-post-writer`
- `stop` · Arrêter ici : fin du parcours

## Mode `jit` · juste à temps (une section) (8 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Onboarding · jit" as skill {
        state "1. section demandée" as s_section
        state "👤 2. accord de lecture" as s_consent_read
        state "3. pré-remplissage" as s_prefill
        state "👤 4. questions" as s_questions
        state "5. aperçu" as s_preview
        state "👤 6. écriture" as s_write
        state "7. compte rendu" as s_report
        state "8. retour" as s_handback
        [*] --> s_section
        s_section --> s_consent_read
        s_consent_read --> s_prefill
        s_prefill --> s_questions
        s_questions --> s_preview
        s_preview --> s_write
        s_write --> s_report
        s_report --> s_handback
        s_write --> s_questions : boucle
        s_write --> s_preview : boucle
        s_handback --> [*]
    }
    [*] --> skill
    skill --> [*]
    class s_consent_read,s_write optional
```
