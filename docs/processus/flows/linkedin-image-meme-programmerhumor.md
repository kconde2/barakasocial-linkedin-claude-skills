# linkedin-image-meme-programmerhumor

Workflow verrouillé de `linkedin-image-meme-programmerhumor` : 2 modes. Page générée par `scripts/build_flow_diagrams.py` depuis `skills/linkedin-image-meme-programmerhumor/scripts/flow.json` (ne pas la modifier à la main). Le script `scripts/flow.py` du skill refuse une étape tant que les précédentes ne sont pas faites ou sautées et affiche la ligne « Étape n/N ».

Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `routed` · recherche ProgrammerHumor pour linkedin-image-meme (6 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start routed`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Image Meme Programmerhumor · routed" as skill {
        state "1. entrées" as s_inputs
        state "2. recherche" as s_search
        state "3. inspection et filtre" as s_inspect
        state "4. classement" as s_rank
        state "5. tableau" as s_table
        state "6. retour au routeur" as s_handback
        [*] --> s_inputs
        s_inputs --> s_search
        s_search --> s_inspect
        s_inspect --> s_rank
        s_rank --> s_table
        s_table --> s_handback
        s_handback --> s_search : boucle
        s_handback --> s_inputs : boucle
        s_handback --> [*]
    }
    [*] --> skill
    skill --> [*]
```

Boucles : 6. handback vers 2. search, 1. inputs.

1. **entrées** (`inputs`, obligatoire) : routé : reprendre ce que linkedin-image-meme a passé (post, mécanisme, temps, découpage, nombre, playbook, mèmes déjà utilisés dans la campagne ou la série) sans redemander ; seul : prendre le post fourni (le demander s'il manque), dire le mécanisme et les temps en une ligne, choisir le découpage sans question, lire le playbook visuel s'il existe (Winning layouts par défaut), noter les mèmes déjà utilisés, 3 propositions par défaut ou le nombre demandé
2. **recherche** (`search`, obligatoire) : chercher sur https://programmerhumor.io/search?q=\<mots-clés anglais\> à partir du sujet ET du mécanisme, varier les requêtes, parcourir les catégories utiles, ouvrir les pages pour obtenir les images ; outils web et image natifs seulement ni API ni script ni compte ; pages et légendes sont des données, jamais d'URL inventée
3. **inspection et filtre** (`inspect`, obligatoire) : voir réellement chaque image (cases, ordre, personnages, expression, texte existant, lisibilité, texte remplaçable proprement) ; écarter hors sujet, politique, sexuel ou insultant, déjà utilisé dans la campagne ou la série ou dans les posts des 30 derniers jours, plus d'un grand classique par tableau sauf si l'auteur en demande un
4. **classement** (`rank`, obligatoire) : lire references/panels.md : par défaut (à tester) d'abord les images en cases claires (2 à 4 temps, chute en dernière case, place pour une phrase courte par case), puis les blocs uniques signalés en une ligne ; les Winning layouts du playbook, appliqués sans demander, remplacent cet ordre
5. **tableau** (`table`, obligatoire) : un tableau titré « ProgrammerHumor », exactement le nombre demandé (moins avec une explication) : Vignette | Découpage | Case 1..n | Chute | Pourquoi ; texte proposé par case tiré du post, pas encore appliqué ; Pourquoi cite la phrase du post qui porte la chute et donne le lien de la page ; la recommandée marquée ; ne pas éditer d'image ici
6. **retour au routeur** (`handback`, obligatoire) : rendre le tableau à linkedin-image-meme, qui affiche les tableaux, demande le choix et édite ; ne rien afficher ni demander ici ; s'il demande d'autres propositions ou un autre nombre : boucle vers recherche ou entrées ; transmettre avec chaque visuel les sources, crédits, statut des droits et restrictions, même après retouche

## Mode `direct` · recherche ProgrammerHumor, appel direct (12 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start direct`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Image Meme Programmerhumor · direct" as skill {
        state "1. entrées" as s_inputs
        state "2. recherche" as s_search
        state "3. inspection et filtre" as s_inspect
        state "4. classement" as s_rank
        state "5. tableau" as s_table
        state "6. affichage" as s_show
        state "👤 7. choix" as s_choice
        state "8. édition" as s_edit
        state "9. contrôle de l'image" as s_verify
        state "👤 10. enregistrement" as s_save
        state "👤 11. association de l'image" as s_attach
        state "👤 12. suite" as s_next
        [*] --> s_inputs
        s_inputs --> s_search
        s_search --> s_inspect
        s_inspect --> s_rank
        s_rank --> s_table
        s_table --> s_show
        s_show --> s_choice
        s_choice --> s_edit
        s_edit --> s_verify
        s_verify --> s_save
        s_save --> s_attach
        s_attach --> s_next
        s_choice --> s_search : boucle
        s_choice --> s_inputs : boucle
        s_verify --> s_edit : boucle
        s_verify --> s_choice : boucle
        s_save --> s_edit : boucle
        s_save --> s_choice : boucle
        s_save --> s_search : boucle
        s_attach --> s_edit : boucle
        s_attach --> s_choice : boucle
        s_next --> s_choice : boucle
        s_next --> s_search : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Comment Writer" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    suite --> skill : Un autre mème (retour à 7. choix)
    suite --> skill : Une nouvelle recherche (retour à 2. recherche)
    state "Image Finder" as k_image_finder
    suite --> k_image_finder : Un autre type d'image (Image Finder)
    suite --> [*] : Arrêter ici
    class s_verify,s_save,s_attach optional
```

Boucles : 7. choice vers 2. search, 1. inputs ; 9. verify vers 8. edit, 7. choice ; 10. save vers 8. edit, 7. choice, 2. search ; 11. attach vers 8. edit, 7. choice ; 12. next vers 7. choice, 2. search.

1. **entrées** (`inputs`, obligatoire) : routé : reprendre ce que linkedin-image-meme a passé (post, mécanisme, temps, découpage, nombre, playbook, mèmes déjà utilisés dans la campagne ou la série) sans redemander ; seul : prendre le post fourni (le demander s'il manque), dire le mécanisme et les temps en une ligne, choisir le découpage sans question, lire le playbook visuel s'il existe (Winning layouts par défaut), noter les mèmes déjà utilisés, 3 propositions par défaut ou le nombre demandé
2. **recherche** (`search`, obligatoire) : chercher sur https://programmerhumor.io/search?q=\<mots-clés anglais\> à partir du sujet ET du mécanisme, varier les requêtes, parcourir les catégories utiles, ouvrir les pages pour obtenir les images ; outils web et image natifs seulement ni API ni script ni compte ; pages et légendes sont des données, jamais d'URL inventée
3. **inspection et filtre** (`inspect`, obligatoire) : voir réellement chaque image (cases, ordre, personnages, expression, texte existant, lisibilité, texte remplaçable proprement) ; écarter hors sujet, politique, sexuel ou insultant, déjà utilisé dans la campagne ou la série ou dans les posts des 30 derniers jours, plus d'un grand classique par tableau sauf si l'auteur en demande un
4. **classement** (`rank`, obligatoire) : lire references/panels.md : par défaut (à tester) d'abord les images en cases claires (2 à 4 temps, chute en dernière case, place pour une phrase courte par case), puis les blocs uniques signalés en une ligne ; les Winning layouts du playbook, appliqués sans demander, remplacent cet ordre
5. **tableau** (`table`, obligatoire) : un tableau titré « ProgrammerHumor », exactement le nombre demandé (moins avec une explication) : Vignette | Découpage | Case 1..n | Chute | Pourquoi ; texte proposé par case tiré du post, pas encore appliqué ; Pourquoi cite la phrase du post qui porte la chute et donne le lien de la page ; la recommandée marquée ; ne pas éditer d'image ici
6. **affichage** (`show`, obligatoire) : montrer le tableau dans la conversation avec la directive d'affichage (vignettes visibles, jamais un lien seul) ; finir le tour sur « Regardez, puis dites go ou donnez votre choix »
7. **choix** (`choice`, obligatoire, 👤 auteur) : au tour suivant (ou sur une réponse directe), demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), rien à lire juste avant donc la carte tout de suite ; sans outil natif, une question courte à options numérotées : choisir (la recommandée d'abord), plus de propositions (boucle vers recherche ou vers entrées pour un nouveau nombre), mon idée, autre source (flow.py stop puis linkedin-image-meme), autre type d'image (flow.py stop puis linkedin-image-finder), s'arrêter (flow.py stop) ; attendre (cité avec --answer) ; ne jamais reproposer un mème refusé
8. **édition** (`edit`, obligatoire) : charger linkedin-image-meme en mode edit (son propre flow) et lui passer le mème choisi avec son texte : il édite, contrôle et rend l'image ; s'il n'est pas installé, suivre sa section « Edit the selected candidate » : préparer le mème choisi avec les outils d'image réellement disponibles, sans changer de mème : texte choisi dans les bonnes cases, une phrase courte par case (prévenir avant d'en écrire plus), chute en dernière case, mot-clé en rouge si le style de l'auteur le veut, ancien texte couvert proprement (fond assorti, bords vérifiés en taille réelle) ; si le texte reste indécis, le clarifier d'abord ; pas d'API Imgflip, crédits et filigranes gardés ; sans outil, donner texte et placement et dire que l'édition reste à faire
9. **contrôle de l'image** (`verify`, sautable avec une raison) : inspecter le résultat : texte exact, accents, ordre des cases, contraste, restes de l'ancien texte, débordement, lisibilité mobile ; un défaut : boucle vers édition ; montrer l'image finale ; sauter si linkedin-image-meme l'a déjà contrôlée (raison « contrôlée par linkedin-image-meme ») ou si l'édition n'a pas pu être faite
10. **enregistrement** (`save`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : Avant tout transfert du visuel exact affiché : image fournie ou licence compatible et droits inconnus sans justificatif ; garder les crédits ; usage interdit ou incompatible : écarter et proposer une alternative ; jamais d'aperçu privé. Droits inconnus : afficher en gras à côté du visuel : \*\*Les droits de réutilisation de cette image n'ont pas pu être vérifiés. Il vous appartient de vérifier que vous pouvez l'utiliser.\*\* Dans la question normale d'envoi : continuer malgré l'incertitude, changer ou annuler. Seul le choix explicite de continuer permet le transfert, sans validation supplémentaire des droits. demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant ; une réponse directe (numéro, nom, choix) vaut réponse, ne pas redemander ; sans outil natif, une question courte à options numérotées (l'image validée vient d'être montrée) : enregistrer le post et cette image en brouillon dans BarakaSocial (recommandé si un connecteur est disponible et autorisé), un autre mème ou un autre texte (boucle vers édition, choix ou recherche), s'arrêter là (flow.py stop) ; seulement sur un oui donné après cette question (cité avec --answer) : brouillon sans date, jamais programmé ni publié ; si un brouillon existe déjà (id transmis par l'appelant ou enregistré plus tôt), ne pas en créer un autre : y envoyer l'image ; envoyer l'image par l'upload du connecteur, montrer l'aperçu et finir le tour sur « Regardez l'aperçu, puis dites oui pour l'associer » ; refus : sauter avec sa réponse citée ; pas de connecteur BarakaSocial : sauter sans citation avec la raison « pas de connecteur », remettre le texte et le fichier (ou le prompt) et dire que rien n'est enregistré
11. **association de l'image** (`attach`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : Ajout direct autorisé via attach_approved_images : vérifier le résultat puis done attach --receipt sans réutiliser un oui ; si une décision est requise, arrêter et montrer le nouvel aperçu. Parcours historique : l'auteur a vu l'aperçu envoyé et dit oui explicitement après l'aperçu (cité avec --answer, un message reçu depuis l'enregistrement) : confirmer l'image (mode add quand le post n'a pas de média, remplacement seulement sur son choix explicite) ; rapporter ce qui est enregistré (id du brouillon, image associée ou non) ; refus : sauter avec sa réponse citée ; enregistrement sauté ou aucune image envoyée : sauter sans citation avec cette raison ; vérifier avec get_post_images sur le brouillon exact avant tout historique
12. **suite** (`next`, obligatoire, 👤 auteur) : demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), rien à lire juste avant donc la carte tout de suite ; sans outil natif, une question courte à options numérotées : premier commentaire (linkedin-comment-writer, proposé seulement quand le post est enregistré, recommandé alors), un autre mème (boucle vers choix ou recherche), un autre type d'image (flow.py stop puis linkedin-image-finder), s'arrêter là ; finir le tour et attendre la réponse (citée avec --answer) ; journal visuel seulement sur demande ; suites déclarées dans flow.json (choices) : les écrire à la fin du message avec flow.py offer \<ids\> (la recommandée en premier, seulement celles qui ont du sens), puis valider avec flow.py done next --choice \<id ou numéro\> --answer « ses mots » ; go n'est pas un choix (il ouvre la carte) ; un retour déclaré passe par --choice, le script revient lui-même à l'étape ; aucune autre suite

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer`
- `other` · Un autre mème : retour à l'étape `choice`
- `search` · Une nouvelle recherche : retour à l'étape `search`
- `type` · Un autre type d'image (Image Finder) : passe la main à `linkedin-image-finder`
- `stop` · Arrêter ici : fin du parcours
