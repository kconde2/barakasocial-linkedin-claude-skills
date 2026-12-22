# linkedin-comment-writer-external

Workflow verrouillé de `linkedin-comment-writer-external` : 1 mode. Page générée par `scripts/build_flow_diagrams.py` depuis `skills/linkedin-comment-writer-external/scripts/flow.json` (ne pas la modifier à la main). Le script `scripts/flow.py` du skill refuse une étape tant que les précédentes ne sont pas faites ou sautées et affiche la ligne « Étape n/N ».

Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `external` · autre publication (6 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start external`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Comment Writer External · external" as skill {
        state "1. lecture" as s_read
        state "2. angle" as s_angle
        state "3. commentaire" as s_write
        state "4. contrôle" as s_check
        state "5. relecture" as s_review
        state "👤 6. il vous plaît ?" as s_like
        [*] --> s_read
        s_read --> s_angle
        s_angle --> s_write
        s_write --> s_check
        s_check --> s_review
        s_review --> s_like
        s_like --> s_write : boucle
        s_like --> s_angle : boucle
        s_like --> [*]
    }
    [*] --> skill
    skill --> [*]
```

Boucles : 6. like vers 3. write, 2. angle.

1. **lecture** (`read`, obligatoire) : Lire le texte fourni du post tiers sans recherche.
2. **angle** (`angle`, obligatoire) : Partir d'un passage précis et choisir un seul apport. Ne demander que les faits indispensables manquants.
3. **commentaire** (`write`, obligatoire) : 1 à 8 lignes. Nuance, vécu réel, désaccord, prolongement, question, humour, ironie sérieuse ou soutien précis. Ni flatterie ni promotion.
4. **contrôle** (`check`, obligatoire) : Contrôle local scripts/check_post.py puis correction et nouvelle relecture.
5. **relecture** (`review`, obligatoire) : relecture du contrat (references/reviewer.md) par un sous-agent si possible, en lui passant les lignes écrites ou validées par l'auteur dans la conversation (jamais à changer pour le style ou le ton, seulement un problème factuel), sinon soi-même avec la même liste ; afficher seulement après « disposition: show », sinon corriger et relire
6. **il vous plaît ?** (`like`, obligatoire, 👤 auteur) : afficher le commentaire (carte Copier via ::preview dans Hermes, bloc de code text en terminal, rien d'autre dedans), finir le tour sur le commentaire avec, dans le chat et non dans une carte qui le masquerait : « Il vous plaît ? Oui, c'est ça / Ajuster (dites ce qui ne va pas) / Autre angle » ; citer la réponse (--answer) ; ajuster : flow.py back write, changer seulement ce que l'auteur nomme et réafficher le commentaire entier ; autre angle : flow.py back angle ; boucler jusqu'à « oui » ; jamais prétendre un changement sans le montrer
