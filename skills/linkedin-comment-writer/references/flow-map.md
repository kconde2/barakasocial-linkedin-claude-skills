# Flow map: linkedin-comment-writer

Generated from `scripts/flow.json` and the shared `references/process.md` (do not edit by hand). Read it to see where you are and what can come next. `scripts/flow.py` stays the authority: it refuses a step out of order and an undeclared choice.

## Where this skill sits

Next steps of the other skills that lead here: `linkedin-post-writer`, `linkedin-post-writer-sales`, `linkedin-post-writer-from-image`, `linkedin-hook-generator`, `linkedin-takeaway-line`, `linkedin-post-analyzer`, `linkedin-image-finder`, `linkedin-image-meme`, `linkedin-image-photo`, `linkedin-image-meme-caption`, `linkedin-image-infographic`, `linkedin-image-meme-programmerhumor`, `linkedin-image-meme-human`, `linkedin-image-meme-imgflip`.
Next steps from here: none.

Legend (French, as shown to the author): Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `first` · premier commentaire (9 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Comment Writer · first" as skill {
        state "1. lecture" as s_read
        state "👤 2. commentaire existant" as s_replace
        state "👤 3. lien annoncé" as s_link
        state "👤 4. angle" as s_angle
        state "5. écriture" as s_write
        state "6. contrôle" as s_check
        state "7. relecture" as s_review
        state "👤 8. il vous plaît ?" as s_like
        state "👤 9. enregistrement avant publication" as s_save
        [*] --> s_read
        s_read --> s_replace
        s_replace --> s_link
        s_link --> s_angle
        s_angle --> s_write
        s_write --> s_check
        s_check --> s_review
        s_review --> s_like
        s_like --> s_save
        s_like --> s_write : boucle
        s_like --> s_angle : boucle
        s_save --> s_write : boucle
        s_save --> s_angle : boucle
        s_save --> [*]
    }
    [*] --> skill
    skill --> [*]
    class s_replace,s_link,s_save optional
```

## Mode `routed` · premier commentaire (appelé par un autre skill) (10 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Comment Writer · routed" as skill {
        state "1. lecture" as s_read
        state "👤 2. commentaire existant" as s_replace
        state "👤 3. lien annoncé" as s_link
        state "👤 4. angle" as s_angle
        state "5. écriture" as s_write
        state "6. contrôle" as s_check
        state "7. relecture" as s_review
        state "👤 8. il vous plaît ?" as s_like
        state "👤 9. enregistrement avant publication" as s_save
        state "10. retour à l'appelant" as s_handback
        [*] --> s_read
        s_read --> s_replace
        s_replace --> s_link
        s_link --> s_angle
        s_angle --> s_write
        s_write --> s_check
        s_check --> s_review
        s_review --> s_like
        s_like --> s_save
        s_save --> s_handback
        s_like --> s_write : boucle
        s_like --> s_angle : boucle
        s_save --> s_write : boucle
        s_save --> s_angle : boucle
        s_handback --> [*]
    }
    [*] --> skill
    skill --> [*]
    class s_replace,s_link,s_save optional
```

## Mode `second` · deuxième commentaire (11 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Comment Writer · second" as skill {
        state "1. lecture" as s_read
        state "2. commentaires gérés" as s_list
        state "👤 3. apport" as s_follow
        state "4. écriture" as s_write
        state "5. contrôle" as s_check
        state "6. relecture" as s_review
        state "👤 7. il vous plaît ?" as s_like
        state "👤 8. choix de l'action" as s_action
        state "9. aperçu sans écriture" as s_prepare
        state "👤 10. accord distinct sur l'aperçu" as s_confirm
        state "11. application et vérification" as s_verify
        [*] --> s_read
        s_read --> s_list
        s_list --> s_follow
        s_follow --> s_write
        s_write --> s_check
        s_check --> s_review
        s_review --> s_like
        s_like --> s_action
        s_action --> s_prepare
        s_prepare --> s_confirm
        s_confirm --> s_verify
        s_like --> s_write : boucle
        s_like --> s_follow : boucle
        s_action --> s_write : boucle
        s_action --> s_follow : boucle
        s_confirm --> s_action : boucle
        s_confirm --> s_write : boucle
        s_confirm --> s_follow : boucle
        s_verify --> [*]
    }
    [*] --> skill
    skill --> [*]
```

## Mode `manage` · commentaire en attente (6 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Comment Writer · manage" as skill {
        state "1. lecture" as s_read
        state "2. commentaires gérés" as s_list
        state "👤 3. choix de l'action" as s_action
        state "4. aperçu sans écriture" as s_prepare
        state "👤 5. accord distinct sur l'aperçu" as s_confirm
        state "6. application et vérification" as s_verify
        [*] --> s_read
        s_read --> s_list
        s_list --> s_action
        s_action --> s_prepare
        s_prepare --> s_confirm
        s_confirm --> s_verify
        s_confirm --> s_action : boucle
        s_verify --> [*]
    }
    [*] --> skill
    skill --> [*]
```

## Mode `reply` · réponse à un commentaire (6 steps)

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Comment Writer · reply" as skill {
        state "1. lecture" as s_read
        state "👤 2. type de commentaire" as s_ctype
        state "3. écriture" as s_write
        state "4. contrôle" as s_check
        state "5. relecture" as s_review
        state "👤 6. il vous plaît ?" as s_like
        [*] --> s_read
        s_read --> s_ctype
        s_ctype --> s_write
        s_write --> s_check
        s_check --> s_review
        s_review --> s_like
        s_like --> s_write : boucle
        s_like --> s_ctype : boucle
        s_like --> [*]
    }
    [*] --> skill
    skill --> [*]
```
