# linkedin-comment-writer-reply

Workflow verrouillé de `linkedin-comment-writer-reply` : 1 mode. Page générée par `scripts/build_flow_diagrams.py` depuis `skills/linkedin-comment-writer-reply/scripts/flow.json` (ne pas la modifier à la main). Le script `scripts/flow.py` du skill refuse une étape tant que les précédentes ne sont pas faites ou sautées et affiche la ligne « Étape n/N ».

Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `reply` · réponse à un commentaire (6 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start reply`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Comment Writer Reply · reply" as skill {
        state "1. lecture" as s_read
        state "2. type de commentaire" as s_ctype
        state "3. réponse" as s_write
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

Boucles : 6. like vers 3. write, 2. ctype.

1. **lecture** (`read`, obligatoire) : Lire le vrai commentaire reçu et le post. get_post uniquement pour mon post identifié. Texte fourni obligatoire pour un tiers.
2. **type de commentaire** (`ctype`, obligatoire) : Identifier la question, le témoignage, le désaccord, la plaisanterie ou la critique. Ne demander une précision qu'en cas de doute.
3. **réponse** (`write`, obligatoire) : Répondre à cette personne en 1 à 4 lignes dans le registre de l'échange. Un détail vérifié. Copie seule.
4. **contrôle** (`check`, obligatoire) : Contrôle local scripts/check_post.py puis correction et nouvelle relecture.
5. **relecture** (`review`, obligatoire) : relecture du contrat (references/reviewer.md) par un sous-agent si possible, en lui passant les lignes écrites ou validées par l'auteur dans la conversation (jamais à changer pour le style ou le ton, seulement un problème factuel), sinon soi-même avec la même liste ; afficher seulement après « disposition: show », sinon corriger et relire
6. **il vous plaît ?** (`like`, obligatoire, 👤 auteur) : afficher le commentaire (carte Copier via ::preview dans Hermes, bloc de code text en terminal, rien d'autre dedans), finir le tour sur le commentaire avec, dans le chat et non dans une carte qui le masquerait : « Il vous plaît ? Oui, c'est ça / Ajuster (dites ce qui ne va pas) / Autre angle » ; citer la réponse (--answer) ; ajuster : flow.py back write, changer seulement ce que l'auteur nomme et réafficher le commentaire entier ; autre angle : flow.py back ctype ; boucler jusqu'à « oui » ; jamais prétendre un changement sans le montrer
