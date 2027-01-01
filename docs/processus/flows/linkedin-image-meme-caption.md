# linkedin-image-meme-caption

Workflow verrouillé de `linkedin-image-meme-caption` : 2 modes. Page générée par `scripts/build_flow_diagrams.py` depuis `skills/linkedin-image-meme-caption/scripts/flow.json` (ne pas la modifier à la main). Le script `scripts/flow.py` du skill refuse une étape tant que les précédentes ne sont pas faites ou sautées et affiche la ligne « Étape n/N ».

Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `routed` · Montage légendé pour Image Meme (7 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start routed`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Image Meme Caption · routed" as skill {
        state "1. entrées" as s_inputs
        state "2. Montage légendé" as s_search
        state "3. inspection" as s_inspect
        state "4. droits" as s_rights
        state "5. galerie" as s_gallery
        state "6. contrôle des propositions" as s_check
        state "7. retour au routeur" as s_handback
        [*] --> s_inputs
        s_inputs --> s_search
        s_search --> s_inspect
        s_inspect --> s_rights
        s_rights --> s_gallery
        s_gallery --> s_check
        s_check --> s_handback
        s_check --> s_gallery : boucle
        s_check --> s_search : boucle
        s_check --> s_rights : boucle
        s_handback --> s_inputs : boucle
        s_handback --> s_search : boucle
        s_handback --> [*]
    }
    [*] --> skill
    skill --> [*]
```

Boucles : 6. check vers 5. gallery, 2. search, 4. rights ; 7. handback vers 1. inputs, 2. search.

1. **entrées** (`inputs`, obligatoire) : routé : reprendre ce que linkedin-image-meme a passé (post, mécanisme, temps, découpage, nombre, playbook, mèmes déjà utilisés dans la campagne ou la série) sans redemander ; seul : prendre le post fourni (le demander s'il manque), dire le mécanisme et les temps en une ligne, choisir le découpage sans question, lire le playbook visuel s'il existe (Winning layouts par défaut), noter les mèmes déjà utilisés, 3 propositions par défaut ou le nombre demandé
2. **Montage légendé** (`search`, obligatoire) : ouvrir les photos originales fournies ou trouvées à la source et leurs conditions ; pas de génération
3. **inspection** (`inspect`, obligatoire) : contrôler objets ou personnages, contraste, vie privée et consentement ; aucune citation inventée attribuée à une personne réelle ; rejeter doublons, données sensibles et refus
4. **droits** (`rights`, obligatoire) : Inspecter la source, le contexte, les personnes, la confidentialité et les crédits. Écarter les usages interdits ou incompatibles et les images trompeuses. Image fournie ou licence compatible : usage normal. Droits inconnus : préparation, rendu normal et choix sans justificatif, sans prétendre à une autorisation.
5. **galerie** (`gallery`, obligatoire) : scripts/caption.py : photo puis légende et chute agrandie, titre puis deux lignes photo à gauche et texte à droite ou titre sur blanc puis scène et bulle orientée vers le personnage sans masquer les visages ; --preview uniquement sur demande privée
6. **contrôle des propositions** (`check`, obligatoire) : inspecter les PNG en grand et sur mobile, textes exacts, accents, séparateurs, crédits, chute et statut des droits
7. **retour au routeur** (`handback`, obligatoire) : rendre galerie, numéros, fichiers, sources, statut et restrictions à linkedin-image-meme qui affiche avant la carte ; aucune écriture distante ; transmettre avec chaque visuel les sources, crédits, statut des droits et restrictions, même après retouche

## Mode `direct` · Montage légendé en direct (13 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start direct`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Image Meme Caption · direct" as skill {
        state "1. entrées" as s_inputs
        state "2. Montage légendé" as s_search
        state "3. inspection" as s_inspect
        state "4. droits" as s_rights
        state "5. galerie" as s_gallery
        state "6. contrôle des propositions" as s_check
        state "7. affichage" as s_show
        state "👤 8. choix" as s_choice
        state "9. contrôle de l'image" as s_verify
        state "👤 10. enregistrement" as s_save
        state "👤 11. association de l'image" as s_attach
        state "12. vérification de l'association" as s_readback
        state "👤 13. suite" as s_next
        [*] --> s_inputs
        s_inputs --> s_search
        s_search --> s_inspect
        s_inspect --> s_rights
        s_rights --> s_gallery
        s_gallery --> s_check
        s_check --> s_show
        s_show --> s_choice
        s_choice --> s_verify
        s_verify --> s_save
        s_save --> s_attach
        s_attach --> s_readback
        s_readback --> s_next
        s_check --> s_gallery : boucle
        s_check --> s_search : boucle
        s_check --> s_rights : boucle
        s_choice --> s_inputs : boucle
        s_choice --> s_search : boucle
        s_choice --> s_gallery : boucle
        s_verify --> s_gallery : boucle
        s_verify --> s_choice : boucle
        s_save --> s_gallery : boucle
        s_save --> s_choice : boucle
        s_save --> s_search : boucle
        s_attach --> s_gallery : boucle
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
    suite --> skill : Un autre modèle (retour à 8. choix)
    suite --> skill : Une nouvelle recherche (retour à 2. Montage légendé)
    state "Image Finder" as k_image_finder
    suite --> k_image_finder : Un autre type d'image (Image Finder)
    suite --> [*] : Arrêter ici
    class s_save,s_attach optional
```

Boucles : 6. check vers 5. gallery, 2. search, 4. rights ; 8. choice vers 1. inputs, 2. search, 5. gallery ; 9. verify vers 5. gallery, 8. choice ; 10. save vers 5. gallery, 8. choice, 2. search ; 11. attach vers 5. gallery, 8. choice ; 13. next vers 8. choice, 2. search.

1. **entrées** (`inputs`, obligatoire) : routé : reprendre ce que linkedin-image-meme a passé (post, mécanisme, temps, découpage, nombre, playbook, mèmes déjà utilisés dans la campagne ou la série) sans redemander ; seul : prendre le post fourni (le demander s'il manque), dire le mécanisme et les temps en une ligne, choisir le découpage sans question, lire le playbook visuel s'il existe (Winning layouts par défaut), noter les mèmes déjà utilisés, 3 propositions par défaut ou le nombre demandé
2. **Montage légendé** (`search`, obligatoire) : ouvrir les photos originales fournies ou trouvées à la source et leurs conditions ; pas de génération
3. **inspection** (`inspect`, obligatoire) : contrôler objets ou personnages, contraste, vie privée et consentement ; aucune citation inventée attribuée à une personne réelle ; rejeter doublons, données sensibles et refus
4. **droits** (`rights`, obligatoire) : Inspecter la source, le contexte, les personnes, la confidentialité et les crédits. Écarter les usages interdits ou incompatibles et les images trompeuses. Image fournie ou licence compatible : usage normal. Droits inconnus : préparation, rendu normal et choix sans justificatif, sans prétendre à une autorisation.
5. **galerie** (`gallery`, obligatoire) : scripts/caption.py : photo puis légende et chute agrandie, titre puis deux lignes photo à gauche et texte à droite ou titre sur blanc puis scène et bulle orientée vers le personnage sans masquer les visages ; --preview uniquement sur demande privée
6. **contrôle des propositions** (`check`, obligatoire) : inspecter les PNG en grand et sur mobile, textes exacts, accents, séparateurs, crédits, chute et statut des droits
7. **affichage** (`show`, obligatoire) : afficher la galerie dans la conversation avec ::preview avant les boutons, textes exacts et statut des droits et chute ; finir le tour sur « Regardez, puis dites go ou donnez votre choix »
8. **choix** (`choice`, obligatoire, 👤 auteur, accord frais) : au tour suivant (ou sur une réponse directe), demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), rien à lire juste avant donc la carte tout de suite ; sans outil natif, une question courte à options numérotées : choisir (la recommandée d'abord), plus de propositions (boucle vers recherche ou vers entrées pour un nouveau nombre), mon idée, autre source (flow.py stop puis linkedin-image-meme), autre type d'image (flow.py stop puis linkedin-image-finder), s'arrêter (flow.py stop) ; attendre (cité avec --answer) ; ne jamais reproposer un mème refusé
9. **contrôle de l'image** (`verify`, obligatoire) : revérifier le statut et l'image choisie, montrer le PNG final et finir le tour ; aucun envoi si aperçu privé ou correction en attente ; toute modification repasse par la galerie
10. **enregistrement** (`save`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : Avant tout transfert du visuel exact affiché : image fournie ou licence compatible et droits inconnus sans justificatif ; garder les crédits ; usage interdit ou incompatible : écarter et proposer une alternative ; jamais d'aperçu privé. Droits inconnus : afficher en gras à côté du visuel : \*\*Les droits de réutilisation de cette image n'ont pas pu être vérifiés. Il vous appartient de vérifier que vous pouvez l'utiliser.\*\* Dans la question normale d'envoi : continuer malgré l'incertitude, changer ou annuler. Seul le choix explicite de continuer permet le transfert, sans validation supplémentaire des droits. demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant ; une réponse directe (numéro, nom, choix) vaut réponse, ne pas redemander ; sans outil natif, une question courte à options numérotées (l'image validée vient d'être montrée ; Montage légendé : mêmes règles de transfert) : enregistrer le post et cette image en brouillon dans BarakaSocial (recommandé si un connecteur est disponible et autorisé), un autre modèle ou un autre texte (boucle vers galerie, choix ou recherche), s'arrêter là (flow.py stop) ; seulement sur un oui donné après cette question (cité avec --answer) : brouillon sans date, jamais programmé ni publié ; si un brouillon existe déjà (id transmis par l'appelant ou enregistré plus tôt), ne pas en créer un autre : y envoyer l'image ; envoyer l'image par l'upload du connecteur, montrer l'aperçu et finir le tour sur « Regardez l'aperçu, puis dites oui pour l'associer » ; refus : sauter avec sa réponse citée ; pas de connecteur BarakaSocial : sauter sans citation avec la raison « pas de connecteur », remettre le texte et le fichier (ou le prompt) et dire que rien n'est enregistré
11. **association de l'image** (`attach`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : Ajout direct autorisé via attach_approved_images : vérifier le résultat puis done attach --receipt sans réutiliser un oui ; si une décision est requise, arrêter et montrer le nouvel aperçu. Parcours historique : l'auteur a vu l'aperçu envoyé et dit oui explicitement après l'aperçu (cité avec --answer, un message reçu depuis l'enregistrement) : confirmer l'image (mode add quand le post n'a pas de média, remplacement seulement sur son choix explicite) ; rapporter ce qui est enregistré (id du brouillon, image associée ou non) ; refus : sauter avec sa réponse citée ; enregistrement sauté ou aucune image envoyée : sauter sans citation avec cette raison
12. **vérification de l'association** (`readback`, obligatoire) : après association uniquement, vérifier dans get_post_images le bon fichier sur le bon brouillon ; sinon signaler la situation exacte
13. **suite** (`next`, obligatoire, 👤 auteur) : demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), carte au tour suivant sur go ; sans outil natif, une question courte à options numérotées : premier commentaire (linkedin-comment-writer, proposé seulement quand le post est enregistré, recommandé alors), un autre modèle (boucle vers choix ou recherche), un autre type d'image (flow.py stop puis linkedin-image-finder), s'arrêter là ; finir le tour et attendre la réponse (citée avec --answer) ; journal visuel seulement sur demande ; suites déclarées dans flow.json (choices) : les écrire à la fin du message avec flow.py offer \<ids\> (la recommandée en premier, seulement celles qui ont du sens), puis valider avec flow.py done next --choice \<id ou numéro\> --answer « ses mots » ; go n'est pas un choix (il ouvre la carte) ; un retour déclaré passe par --choice, le script revient lui-même à l'étape ; aucune autre suite

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer`
- `other` · Un autre modèle : retour à l'étape `choice`
- `search` · Une nouvelle recherche : retour à l'étape `search`
- `type` · Un autre type d'image (Image Finder) : passe la main à `linkedin-image-finder`
- `stop` · Arrêter ici : fin du parcours
