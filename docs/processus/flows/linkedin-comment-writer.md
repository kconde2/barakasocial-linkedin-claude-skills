# linkedin-comment-writer

Workflow verrouillé de `linkedin-comment-writer` : 6 modes. Page générée par `scripts/build_flow_diagrams.py` depuis `skills/linkedin-comment-writer/scripts/flow.json` (ne pas la modifier à la main). Le script `scripts/flow.py` du skill refuse une étape tant que les précédentes ne sont pas faites ou sautées et affiche la ligne « Étape n/N ».

Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `external` · autre publication (1 étape)

Démarrage : `python3 <skill-dir>/scripts/flow.py start external`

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

Boucles : aucune.

1. **orientation** (`route`, obligatoire) : Résoudre la cible et l'intention. Transmettre le contexte sans autorisation d'écriture. En mode routed conserver l'appelant initial.

## Mode `first` · premier commentaire (1 étape)

Démarrage : `python3 <skill-dir>/scripts/flow.py start first`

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

Boucles : aucune.

1. **orientation** (`route`, obligatoire) : Résoudre la cible et l'intention. Transmettre le contexte sans autorisation d'écriture. En mode routed conserver l'appelant initial.

## Mode `routed` · premier commentaire (appelé par un autre skill) (1 étape)

Démarrage : `python3 <skill-dir>/scripts/flow.py start routed`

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

Boucles : aucune.

1. **orientation** (`route`, obligatoire) : Résoudre la cible et l'intention. Transmettre le contexte sans autorisation d'écriture. En mode routed conserver l'appelant initial.

## Mode `second` · deuxième commentaire (1 étape)

Démarrage : `python3 <skill-dir>/scripts/flow.py start second`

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

Boucles : aucune.

1. **orientation** (`route`, obligatoire) : Résoudre la cible et l'intention. Transmettre le contexte sans autorisation d'écriture. En mode routed conserver l'appelant initial.

## Mode `manage` · commentaire en attente (1 étape)

Démarrage : `python3 <skill-dir>/scripts/flow.py start manage`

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

Boucles : aucune.

1. **orientation** (`route`, obligatoire) : Résoudre la cible et l'intention. Transmettre le contexte sans autorisation d'écriture. En mode routed conserver l'appelant initial.

## Mode `reply` · réponse à un commentaire (1 étape)

Démarrage : `python3 <skill-dir>/scripts/flow.py start reply`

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

Boucles : aucune.

1. **orientation** (`route`, obligatoire) : Résoudre la cible et l'intention. Transmettre le contexte sans autorisation d'écriture. En mode routed conserver l'appelant initial.
