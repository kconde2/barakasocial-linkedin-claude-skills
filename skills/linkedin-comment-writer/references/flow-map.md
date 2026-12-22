# Flow map: linkedin-comment-writer

Generated from `scripts/flow.json` and the shared `references/process.md` (do not edit by hand). Read it to see where you are and what can come next. `scripts/flow.py` stays the authority: it refuses a step out of order and an undeclared choice.

## Where this skill sits

Next steps of the other skills that lead here: `linkedin-post-writer`, `linkedin-post-writer-sales`, `linkedin-post-writer-from-image`, `linkedin-hook-generator`, `linkedin-takeaway-line`, `linkedin-post-analyzer`, `linkedin-image-finder`, `linkedin-image-meme`, `linkedin-image-photo`, `linkedin-image-meme-caption`, `linkedin-image-infographic`, `linkedin-image-meme-programmerhumor`, `linkedin-image-meme-human`, `linkedin-image-meme-imgflip`.
Next steps from here: `linkedin-comment-writer-own`, `linkedin-comment-writer-reply`, `linkedin-comment-writer-external`.

Legend (French, as shown to the author): Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `external` · autre publication (1 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Comment Writer · external" as skill {
        state "1. orientation" as s_route
        [*] --> s_route
        s_route --> [*]
    }
    [*] --> skill
    state "Comment Writer External · external" as k_comment_writer_external
    skill --> k_comment_writer_external : relais
```

## Mode `first` · premier commentaire (1 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Comment Writer · first" as skill {
        state "1. orientation" as s_route
        [*] --> s_route
        s_route --> [*]
    }
    [*] --> skill
    state "Comment Writer Own · first" as k_comment_writer_own
    skill --> k_comment_writer_own : relais
```

## Mode `routed` · premier commentaire (appelé par un autre skill) (1 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Comment Writer · routed" as skill {
        state "1. orientation" as s_route
        [*] --> s_route
        s_route --> [*]
    }
    [*] --> skill
    state "Comment Writer Own · routed" as k_comment_writer_own
    skill --> k_comment_writer_own : relais
```

## Mode `second` · deuxième commentaire (1 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Comment Writer · second" as skill {
        state "1. orientation" as s_route
        [*] --> s_route
        s_route --> [*]
    }
    [*] --> skill
    state "Comment Writer Own · second" as k_comment_writer_own
    skill --> k_comment_writer_own : relais
```

## Mode `manage` · commentaire en attente (1 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Comment Writer · manage" as skill {
        state "1. orientation" as s_route
        [*] --> s_route
        s_route --> [*]
    }
    [*] --> skill
    state "Comment Writer Own · manage" as k_comment_writer_own
    skill --> k_comment_writer_own : relais
```

## Mode `reply` · réponse à un commentaire (1 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Comment Writer · reply" as skill {
        state "1. orientation" as s_route
        [*] --> s_route
        s_route --> [*]
    }
    [*] --> skill
    state "Comment Writer Reply · reply" as k_comment_writer_reply
    skill --> k_comment_writer_reply : relais
```
