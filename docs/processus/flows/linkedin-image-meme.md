# linkedin-image-meme

Workflow verrouillé de `linkedin-image-meme` : 3 modes. Page générée par `scripts/build_flow_diagrams.py` depuis `skills/linkedin-image-meme/scripts/flow.json` (ne pas la modifier à la main). Le script `scripts/flow.py` du skill refuse une étape tant que les précédentes ne sont pas faites ou sautées et affiche la ligne « Étape n/N ».

Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `direct` · mème, appel direct (10 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start direct`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Image Meme · direct" as skill {
        state "1. post et mécanisme" as s_post
        state "👤 2. sources et nombre" as s_sources
        state "3. recherche par source" as s_search
        state "4. tableaux" as s_show
        state "👤 5. choix" as s_choice
        state "6. édition" as s_edit
        state "7. contrôle de l'image" as s_verify
        state "👤 8. enregistrement" as s_save
        state "👤 9. association de l'image" as s_attach
        state "👤 10. suite" as s_next
        [*] --> s_post
        s_post --> s_sources
        s_sources --> s_search
        s_search --> s_show
        s_show --> s_choice
        s_choice --> s_edit
        s_edit --> s_verify
        s_verify --> s_save
        s_save --> s_attach
        s_attach --> s_next
        s_choice --> s_search : boucle
        s_choice --> s_sources : boucle
        s_verify --> s_edit : boucle
        s_verify --> s_choice : boucle
        s_save --> s_edit : boucle
        s_save --> s_choice : boucle
        s_save --> s_search : boucle
        s_save --> s_sources : boucle
        s_attach --> s_edit : boucle
        s_attach --> s_choice : boucle
        s_next --> s_choice : boucle
        s_next --> s_sources : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Comment Writer" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    suite --> skill : Un autre mème (retour à 5. choix)
    suite --> skill : D'autres sources (retour à 2. sources et nombre)
    state "Image Finder" as k_image_finder
    suite --> k_image_finder : Un autre type d'image (Image Finder)
    suite --> [*] : Arrêter ici
    class s_edit,s_verify,s_save,s_attach optional
```

Boucles : 5. choice vers 3. search, 2. sources ; 7. verify vers 6. edit, 5. choice ; 8. save vers 6. edit, 5. choice, 3. search, 2. sources ; 9. attach vers 6. edit, 5. choice ; 10. next vers 5. choice, 2. sources.

1. **post et mécanisme** (`post`, obligatoire) : prendre le post fourni (le demander s'il manque ou le lire par un connecteur autorisé) ; dire le mécanisme et les temps en une ligne, lire le playbook visuel s'il existe (Winning layouts par défaut), choisir le découpage sans question ; noter les mèmes déjà utilisés dans la campagne ou la série
2. **sources et nombre** (`sources`, obligatoire, 👤 auteur) : reprendre les sources et le nombre passés par linkedin-image-finder ou nommés par l'auteur (cités avec --answer, sans redemander) ; sinon demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), rien à lire juste avant donc la carte tout de suite ; sans outil natif, une question courte à options numérotées, deux blocs dans le même appel : sources en choix multiple (ProgrammerHumor d'abord, recommandé, puis Imgflip, Visages humains et Montage légendé (une source nommée fixe aussi le type Mème ; ne demander que les choix manquants), pas d'option « les deux ») et nombre (3 par défaut, valable pour chaque source) ; ne jamais choisir une source à la place de l'auteur ; finir le tour et attendre
3. **recherche par source** (`search`, obligatoire) : pour chaque source cochée, charger son spécialiste (../linkedin-image-meme-programmerhumor, ../linkedin-image-meme-imgflip, ../linkedin-image-meme-human, ../linkedin-image-meme-caption) en mode routed et lui passer post, mécanisme, temps, découpage, nombre, playbook et mèmes déjà utilisés (campagne, série, posts des 30 derniers jours si l'historique existe) ; le nombre vaut pour CHAQUE source, cherchée séparément, jamais complétée par l'autre ; une source qui trouve moins de candidats vérifiés en montre moins et le dit ; spécialiste absent : le dire et proposer de l'installer ou de chercher avec les règles générales (sauf Visages humains et Montage légendé : pas de solution de repli sans spécialiste)
4. **tableaux** (`show`, obligatoire) : vérifier d'abord : aucun doublon entre tableaux, au plus un grand classique par tableau (sauf demande de l'auteur), aucun mème déjà utilisé ni refusé ; un tableau par source, ProgrammerHumor d'abord, titré par sa source : Vignette | Découpage | Case 1..n | Chute | Pourquoi, une vignette par mème, la recommandée marquée, visibles dans la conversation avec la directive d'affichage ; finir le tour sur « Regardez, puis dites go ou donnez votre choix » ; montrer les montages locaux contrôlés sans générer de photos, associer ni publier pendant la recherche
5. **choix** (`choice`, obligatoire, 👤 auteur) : au tour suivant (ou sur une réponse directe), demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), rien à lire juste avant donc la carte tout de suite ; sans outil natif, une question courte à options numérotées : choisir un mème (numéroté sur tous les tableaux), plus de propositions (boucle vers recherche ou vers sources pour un nouveau nombre), mon idée, changer de sources (boucle vers sources), autre type d'image (routé : sauter édition et contrôle avec la raison « autre type demandé », puis retour à linkedin-image-finder, qui boucle vers type ; direct : flow.py stop et charger linkedin-image-finder), s'arrêter (routé : sauter édition et contrôle avec la raison « arrêté par l'auteur », puis retour à linkedin-image-finder ; direct : flow.py stop) ; attendre (cité avec --answer) ; ne jamais reproposer un mème refusé
6. **édition** (`edit`, sautable avec une raison) : Montage légendé : garder le rendu contrôlé (photo au-dessus de la légende sur fond blanc ou titre puis deux lignes, photos contrastées à gauche et texte à droite, sujets différents possibles), transmettre les sources et les droits, refaire contrôler toute modification par le spécialiste ; Visages humains : reprendre le JPG contrôlé, transmettre le rapport et les restrictions ; sinon préparer le mème choisi avec les outils d'image réellement disponibles, sans changer de mème : texte choisi dans les bonnes cases, une phrase courte par case (prévenir avant d'en écrire plus), chute en dernière case, mot-clé en rouge si le style de l'auteur le veut, ancien texte couvert proprement (fond assorti, bords vérifiés en taille réelle) ; si le texte reste indécis, le clarifier d'abord ; pas d'API Imgflip, crédits et filigranes gardés ; sans outil, donner texte et placement et dire que l'édition reste à faire ; mode edit : le mème et son texte viennent de l'appelant, ne pas les redemander ; sauter seulement en mode routed quand l'auteur s'est arrêté ou a demandé un autre type au choix (raison dite) ; conserver les crédits, le statut des droits et les restrictions pour le retour, sans reconduire les accords
7. **contrôle de l'image** (`verify`, sautable avec une raison) : inspecter le résultat : texte exact, accents, ordre des cases, contraste, restes de l'ancien texte, débordement, lisibilité mobile ; un défaut : boucle vers édition ; montrer l'image finale avec un fichier téléchargeable ; sauter seulement si l'édition n'a pas pu être faite ou a été sautée
8. **enregistrement** (`save`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : Avant tout transfert du visuel exact affiché : image fournie ou licence compatible et droits inconnus sans justificatif ; garder les crédits ; usage interdit ou incompatible : écarter et proposer une alternative ; jamais d'aperçu privé. Droits inconnus : afficher en gras à côté du visuel : \*\*Les droits de réutilisation de cette image n'ont pas pu être vérifiés. Il vous appartient de vérifier que vous pouvez l'utiliser.\*\* Dans la question normale d'envoi : continuer malgré l'incertitude, changer ou annuler. Seul le choix explicite de continuer permet le transfert, sans validation supplémentaire des droits. demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant ; une réponse directe (numéro, nom, choix) vaut réponse, ne pas redemander ; sans outil natif, une question courte à options numérotées (l'image validée vient d'être montrée ; Visages humains et Montage légendé : mêmes règles de transfert) : enregistrer le post et cette image en brouillon dans BarakaSocial (recommandé si un connecteur est disponible et autorisé), un autre mème ou un autre texte (boucle vers édition, choix, recherche ou sources), s'arrêter là (flow.py stop) ; seulement sur un oui donné après cette question (cité avec --answer) : brouillon sans date, jamais programmé ni publié ; si un brouillon existe déjà (id transmis par l'appelant ou enregistré plus tôt), ne pas en créer un autre : y envoyer l'image ; envoyer l'image par l'upload du connecteur, montrer l'aperçu et finir le tour sur « Regardez l'aperçu, puis dites oui pour l'associer » ; refus : sauter avec sa réponse citée ; pas de connecteur BarakaSocial : sauter sans citation avec la raison « pas de connecteur », remettre le texte et le fichier (ou le prompt) et dire que rien n'est enregistré
9. **association de l'image** (`attach`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : Ajout direct autorisé via attach_approved_images : vérifier le résultat puis done attach --receipt sans réutiliser un oui ; si une décision est requise, arrêter et montrer le nouvel aperçu. Parcours historique : Visages humains et Montage légendé : respecter l'accord d'envoi sur le fichier inchangé, jamais un aperçu privé ; vérifier le fichier associé sur le bon brouillon avec get_post_images ; Visages humains seulement : human.py record uniquement après association vérifiée par get_post_images ; l'auteur a vu l'aperçu envoyé et dit oui explicitement après l'aperçu (cité avec --answer, un message reçu depuis l'enregistrement) : confirmer l'image (mode add quand le post n'a pas de média, remplacement seulement sur son choix explicite) ; rapporter ce qui est enregistré (id du brouillon, image associée ou non) ; refus : sauter avec sa réponse citée ; enregistrement sauté ou aucune image envoyée : sauter sans citation avec cette raison
10. **suite** (`next`, obligatoire, 👤 auteur) : demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), rien à lire juste avant donc la carte tout de suite ; sans outil natif, une question courte à options numérotées : premier commentaire (linkedin-comment-writer, proposé seulement quand le post est enregistré, recommandé alors), un autre mème (boucle vers choix ou sources), un autre type d'image (flow.py stop puis linkedin-image-finder), s'arrêter là ; finir le tour et attendre la réponse (citée avec --answer) ; journal visuel seulement sur demande ; suites déclarées dans flow.json (choices) : les écrire à la fin du message avec flow.py offer \<ids\> (la recommandée en premier, seulement celles qui ont du sens), puis valider avec flow.py done next --choice \<id ou numéro\> --answer « ses mots » ; go n'est pas un choix (il ouvre la carte) ; un retour déclaré passe par --choice, le script revient lui-même à l'étape ; aucune autre suite

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer`
- `other` · Un autre mème : retour à l'étape `choice`
- `sources` · D'autres sources : retour à l'étape `sources`
- `type` · Un autre type d'image (Image Finder) : passe la main à `linkedin-image-finder`
- `stop` · Arrêter ici : fin du parcours

## Mode `routed` · mème, routé par linkedin-image-finder (7 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start routed`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Image Meme · routed" as skill {
        state "👤 1. sources et nombre" as s_sources
        state "2. recherche par source" as s_search
        state "3. tableaux" as s_show
        state "👤 4. choix" as s_choice
        state "5. édition" as s_edit
        state "6. contrôle de l'image" as s_verify
        state "7. retour à l'appelant" as s_handback
        [*] --> s_sources
        s_sources --> s_search
        s_search --> s_show
        s_show --> s_choice
        s_choice --> s_edit
        s_edit --> s_verify
        s_verify --> s_handback
        s_choice --> s_search : boucle
        s_choice --> s_sources : boucle
        s_verify --> s_edit : boucle
        s_verify --> s_choice : boucle
        s_handback --> s_edit : boucle
        s_handback --> s_choice : boucle
        s_handback --> s_sources : boucle
        s_handback --> [*]
    }
    [*] --> skill
    skill --> [*]
    class s_edit,s_verify optional
```

Boucles : 4. choice vers 2. search, 1. sources ; 6. verify vers 5. edit, 4. choice ; 7. handback vers 5. edit, 4. choice, 1. sources.

1. **sources et nombre** (`sources`, obligatoire, 👤 auteur) : reprendre les sources et le nombre passés par linkedin-image-finder ou nommés par l'auteur (cités avec --answer, sans redemander) ; sinon demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), rien à lire juste avant donc la carte tout de suite ; sans outil natif, une question courte à options numérotées, deux blocs dans le même appel : sources en choix multiple (ProgrammerHumor d'abord, recommandé, puis Imgflip, Visages humains et Montage légendé (une source nommée fixe aussi le type Mème ; ne demander que les choix manquants), pas d'option « les deux ») et nombre (3 par défaut, valable pour chaque source) ; ne jamais choisir une source à la place de l'auteur ; finir le tour et attendre
2. **recherche par source** (`search`, obligatoire) : pour chaque source cochée, charger son spécialiste (../linkedin-image-meme-programmerhumor, ../linkedin-image-meme-imgflip, ../linkedin-image-meme-human, ../linkedin-image-meme-caption) en mode routed et lui passer post, mécanisme, temps, découpage, nombre, playbook et mèmes déjà utilisés (campagne, série, posts des 30 derniers jours si l'historique existe) ; le nombre vaut pour CHAQUE source, cherchée séparément, jamais complétée par l'autre ; une source qui trouve moins de candidats vérifiés en montre moins et le dit ; spécialiste absent : le dire et proposer de l'installer ou de chercher avec les règles générales (sauf Visages humains et Montage légendé : pas de solution de repli sans spécialiste)
3. **tableaux** (`show`, obligatoire) : vérifier d'abord : aucun doublon entre tableaux, au plus un grand classique par tableau (sauf demande de l'auteur), aucun mème déjà utilisé ni refusé ; un tableau par source, ProgrammerHumor d'abord, titré par sa source : Vignette | Découpage | Case 1..n | Chute | Pourquoi, une vignette par mème, la recommandée marquée, visibles dans la conversation avec la directive d'affichage ; finir le tour sur « Regardez, puis dites go ou donnez votre choix » ; montrer les montages locaux contrôlés sans générer de photos, associer ni publier pendant la recherche
4. **choix** (`choice`, obligatoire, 👤 auteur) : au tour suivant (ou sur une réponse directe), demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), rien à lire juste avant donc la carte tout de suite ; sans outil natif, une question courte à options numérotées : choisir un mème (numéroté sur tous les tableaux), plus de propositions (boucle vers recherche ou vers sources pour un nouveau nombre), mon idée, changer de sources (boucle vers sources), autre type d'image (routé : sauter édition et contrôle avec la raison « autre type demandé », puis retour à linkedin-image-finder, qui boucle vers type ; direct : flow.py stop et charger linkedin-image-finder), s'arrêter (routé : sauter édition et contrôle avec la raison « arrêté par l'auteur », puis retour à linkedin-image-finder ; direct : flow.py stop) ; attendre (cité avec --answer) ; ne jamais reproposer un mème refusé
5. **édition** (`edit`, sautable avec une raison) : Montage légendé : garder le rendu contrôlé (photo au-dessus de la légende sur fond blanc ou titre puis deux lignes, photos contrastées à gauche et texte à droite, sujets différents possibles), transmettre les sources et les droits, refaire contrôler toute modification par le spécialiste ; Visages humains : reprendre le JPG contrôlé, transmettre le rapport et les restrictions ; sinon préparer le mème choisi avec les outils d'image réellement disponibles, sans changer de mème : texte choisi dans les bonnes cases, une phrase courte par case (prévenir avant d'en écrire plus), chute en dernière case, mot-clé en rouge si le style de l'auteur le veut, ancien texte couvert proprement (fond assorti, bords vérifiés en taille réelle) ; si le texte reste indécis, le clarifier d'abord ; pas d'API Imgflip, crédits et filigranes gardés ; sans outil, donner texte et placement et dire que l'édition reste à faire ; mode edit : le mème et son texte viennent de l'appelant, ne pas les redemander ; sauter seulement en mode routed quand l'auteur s'est arrêté ou a demandé un autre type au choix (raison dite) ; conserver les crédits, le statut des droits et les restrictions pour le retour, sans reconduire les accords
6. **contrôle de l'image** (`verify`, sautable avec une raison) : inspecter le résultat : texte exact, accents, ordre des cases, contraste, restes de l'ancien texte, débordement, lisibilité mobile ; un défaut : boucle vers édition ; montrer l'image finale avec un fichier téléchargeable ; sauter seulement si l'édition n'a pas pu être faite ou a été sautée
7. **retour à l'appelant** (`handback`, obligatoire) : routé : rendre l'image contrôlée (ou « arrêté par l'auteur », « autre type demandé ») à linkedin-image-finder, qui reprend son flow (prompt et génération sautés, enregistrement, suite) ; mode edit : rendre l'image à l'appelant (spécialiste ProgrammerHumor ou Imgflip en appel direct, linkedin-post-writer-from-image), qui reprend son propre flow ; ne poser ici ni enregistrement ni suite ; transmettre avec chaque visuel les sources, crédits, statut des droits et restrictions, même après retouche

## Mode `edit` · édition d'un mème déjà choisi par l'appelant (3 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start edit`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Image Meme · edit" as skill {
        state "1. édition" as s_edit
        state "2. contrôle de l'image" as s_verify
        state "3. retour à l'appelant" as s_handback
        [*] --> s_edit
        s_edit --> s_verify
        s_verify --> s_handback
        s_verify --> s_edit : boucle
        s_handback --> s_edit : boucle
        s_handback --> [*]
    }
    [*] --> skill
    skill --> [*]
    class s_edit,s_verify optional
```

Boucles : 2. verify vers 1. edit ; 3. handback vers 1. edit.

1. **édition** (`edit`, sautable avec une raison) : Montage légendé : garder le rendu contrôlé (photo au-dessus de la légende sur fond blanc ou titre puis deux lignes, photos contrastées à gauche et texte à droite, sujets différents possibles), transmettre les sources et les droits, refaire contrôler toute modification par le spécialiste ; Visages humains : reprendre le JPG contrôlé, transmettre le rapport et les restrictions ; sinon préparer le mème choisi avec les outils d'image réellement disponibles, sans changer de mème : texte choisi dans les bonnes cases, une phrase courte par case (prévenir avant d'en écrire plus), chute en dernière case, mot-clé en rouge si le style de l'auteur le veut, ancien texte couvert proprement (fond assorti, bords vérifiés en taille réelle) ; si le texte reste indécis, le clarifier d'abord ; pas d'API Imgflip, crédits et filigranes gardés ; sans outil, donner texte et placement et dire que l'édition reste à faire ; mode edit : le mème et son texte viennent de l'appelant, ne pas les redemander ; sauter seulement en mode routed quand l'auteur s'est arrêté ou a demandé un autre type au choix (raison dite) ; conserver les crédits, le statut des droits et les restrictions pour le retour, sans reconduire les accords
2. **contrôle de l'image** (`verify`, sautable avec une raison) : inspecter le résultat : texte exact, accents, ordre des cases, contraste, restes de l'ancien texte, débordement, lisibilité mobile ; un défaut : boucle vers édition ; montrer l'image finale avec un fichier téléchargeable ; sauter seulement si l'édition n'a pas pu être faite ou a été sautée
3. **retour à l'appelant** (`handback`, obligatoire) : routé : rendre l'image contrôlée (ou « arrêté par l'auteur », « autre type demandé ») à linkedin-image-finder, qui reprend son flow (prompt et génération sautés, enregistrement, suite) ; mode edit : rendre l'image à l'appelant (spécialiste ProgrammerHumor ou Imgflip en appel direct, linkedin-post-writer-from-image), qui reprend son propre flow ; ne poser ici ni enregistrement ni suite ; transmettre avec chaque visuel les sources, crédits, statut des droits et restrictions, même après retouche
