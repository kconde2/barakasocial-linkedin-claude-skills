# linkedin-image-meme

Workflow verrouillé de `linkedin-image-meme` : 3 modes. Page générée par `scripts/build_flow_diagrams.py` depuis `skills/linkedin-image-meme/scripts/flow.json` (ne pas la modifier à la main). Le script `scripts/flow.py` du skill refuse une étape tant que les précédentes ne sont pas faites ou sautées et affiche la ligne « Étape n/N ».

Légende : `[[ double bordure ]]` étape obligatoire (ne peut pas être sautée) · `[ simple ]` étape que l'agent peut sauter en disant pourquoi · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche en pointillés : boucle que l'auteur peut demander, de l'étape d'où part la flèche vers une étape antérieure.

## Mode `direct` · mème, appel direct (10 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start direct`

```mermaid
flowchart TD
    s_post[["1. post et mécanisme"]]
    s_sources[["👤 2. sources et nombre<br/><small>réponse de l'auteur</small>"]]
    s_search[["3. recherche par source"]]
    s_show[["4. tableaux"]]
    s_choice[["👤 5. choix<br/><small>réponse de l'auteur</small>"]]
    s_edit["6. édition"]
    s_verify["7. contrôle de l'image"]
    s_save["👤 8. enregistrement<br/><small>accord de l'auteur donné après la question · sautable si la condition du skill est remplie</small>"]
    s_attach["👤 9. association de l'image<br/><small>accord de l'auteur donné après la question · sautable si la condition du skill est remplie</small>"]
    s_next[["👤 10. suite<br/><small>réponse de l'auteur</small>"]]
    s_post --> s_sources
    s_sources --> s_search
    s_search --> s_show
    s_show --> s_choice
    s_choice --> s_edit
    s_edit --> s_verify
    s_verify --> s_save
    s_save --> s_attach
    s_attach --> s_next
    s_choice -.->|boucle depuis 5| s_search
    s_choice -.->|boucle depuis 5| s_sources
    s_verify -.->|boucle depuis 7| s_edit
    s_verify -.->|boucle depuis 7| s_choice
    s_save -.->|boucle depuis 8| s_edit
    s_save -.->|boucle depuis 8| s_choice
    s_save -.->|boucle depuis 8| s_search
    s_save -.->|boucle depuis 8| s_sources
    s_attach -.->|boucle depuis 9| s_edit
    s_attach -.->|boucle depuis 9| s_choice
    s_next -.->|boucle depuis 10| s_choice
    s_next -.->|boucle depuis 10| s_sources
```

Boucles : 5. choice vers 3. search, 2. sources ; 7. verify vers 6. edit, 5. choice ; 8. save vers 6. edit, 5. choice, 3. search, 2. sources ; 9. attach vers 6. edit, 5. choice ; 10. next vers 5. choice, 2. sources.

1. **post et mécanisme** (`post`, obligatoire) : prendre le post fourni (le demander s'il manque ou le lire par un connecteur autorisé) ; dire le mécanisme et les temps en une ligne, lire le playbook visuel s'il existe (Winning layouts par défaut), choisir le découpage sans question ; noter les mèmes déjà utilisés dans la campagne ou la série
2. **sources et nombre** (`sources`, obligatoire, 👤 auteur) : reprendre les sources et le nombre passés par linkedin-image-finder ou nommés par l'auteur (cités avec --answer, sans redemander) ; sinon demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), rien à lire juste avant donc la carte tout de suite ; sans outil natif, une question courte à options numérotées, deux blocs dans le même appel : sources en choix multiple (ProgrammerHumor d'abord, recommandé, puis Imgflip, pas d'option « les deux ») et nombre (3 par défaut, valable pour chaque source) ; ne jamais choisir une source à la place de l'auteur ; finir le tour et attendre
3. **recherche par source** (`search`, obligatoire) : pour chaque source cochée, charger son spécialiste (../linkedin-image-meme-programmerhumor, ../linkedin-image-meme-imgflip) en mode routed et lui passer post, mécanisme, temps, découpage, nombre, playbook et mèmes déjà utilisés (campagne, série, posts des 30 derniers jours si l'historique existe) ; le nombre vaut pour CHAQUE source, cherchée séparément, jamais complétée par l'autre ; une source qui trouve moins de candidats vérifiés en montre moins et le dit ; spécialiste absent : le dire et proposer de l'installer ou de chercher avec les règles générales
4. **tableaux** (`show`, obligatoire) : vérifier d'abord : aucun doublon entre tableaux, au plus un grand classique par tableau (sauf demande de l'auteur), aucun mème déjà utilisé ni refusé ; un tableau par source, ProgrammerHumor d'abord, titré par sa source : Vignette | Découpage | Case 1..n | Chute | Pourquoi, une vignette par mème, la recommandée marquée, visibles dans la conversation avec la directive d'affichage ; finir le tour sur « Regardez, puis dites go ou donnez votre choix » ; ne rien générer, associer ni publier pendant la recherche
5. **choix** (`choice`, obligatoire, 👤 auteur) : au tour suivant (ou sur une réponse directe), demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), rien à lire juste avant donc la carte tout de suite ; sans outil natif, une question courte à options numérotées : choisir un mème (numéroté sur les deux tableaux), plus de propositions (boucle vers recherche ou vers sources pour un nouveau nombre), mon idée, changer de sources (boucle vers sources), autre type d'image (routé : sauter édition et contrôle avec la raison « autre type demandé », puis retour à linkedin-image-finder, qui boucle vers type ; direct : flow.py stop et charger linkedin-image-finder), s'arrêter (routé : sauter édition et contrôle avec la raison « arrêté par l'auteur », puis retour à linkedin-image-finder ; direct : flow.py stop) ; attendre (cité avec --answer) ; ne jamais reproposer un mème refusé
6. **édition** (`edit`, sautable avec une raison) : préparer le mème choisi avec les outils d'image réellement disponibles, sans changer de mème : texte choisi dans les bonnes cases, une phrase courte par case (prévenir avant d'en écrire plus), chute en dernière case, mot-clé en rouge si le style de l'auteur le veut, ancien texte couvert proprement (fond assorti, bords vérifiés en taille réelle) ; si le texte reste indécis, le clarifier d'abord ; pas d'API Imgflip, crédits et filigranes gardés ; sans outil, donner texte et placement et dire que l'édition reste à faire ; mode edit : le mème et son texte viennent de l'appelant, ne pas les redemander ; sauter seulement en mode routed quand l'auteur s'est arrêté ou a demandé un autre type au choix (raison dite)
7. **contrôle de l'image** (`verify`, sautable avec une raison) : inspecter le résultat : texte exact, accents, ordre des cases, contraste, restes de l'ancien texte, débordement, lisibilité mobile ; un défaut : boucle vers édition ; montrer l'image finale avec un fichier téléchargeable ; sauter seulement si l'édition n'a pas pu être faite ou a été sautée
8. **enregistrement** (`save`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant ; une réponse directe (numéro, nom, choix) vaut réponse, ne pas redemander ; sans outil natif, une question courte à options numérotées (l'image validée vient d'être montrée) : enregistrer le post et cette image en brouillon dans BarakaSocial (recommandé si un connecteur est disponible et autorisé), un autre mème ou un autre texte (boucle vers édition, choix, recherche ou sources), s'arrêter là (flow.py stop) ; seulement sur un oui donné après cette question (cité avec --answer) : brouillon sans date, jamais programmé ni publié ; si un brouillon existe déjà (id transmis par l'appelant ou enregistré plus tôt), ne pas en créer un autre : y envoyer l'image ; envoyer l'image par l'upload du connecteur, montrer l'aperçu et finir le tour sur « Regardez l'aperçu, puis dites oui pour l'associer » ; refus : sauter avec sa réponse citée ; pas de connecteur BarakaSocial : sauter sans citation avec la raison « pas de connecteur », remettre le texte et le fichier (ou le prompt) et dire que rien n'est enregistré
9. **association de l'image** (`attach`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : l'auteur a vu l'aperçu envoyé et dit oui explicitement après l'aperçu (cité avec --answer, un message reçu depuis l'enregistrement) : confirmer l'image (mode add quand le post n'a pas de média, remplacement seulement sur son choix explicite) ; rapporter ce qui est enregistré (id du brouillon, image associée ou non) ; refus : sauter avec sa réponse citée ; enregistrement sauté ou aucune image envoyée : sauter sans citation avec cette raison
10. **suite** (`next`, obligatoire, 👤 auteur) : demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), rien à lire juste avant donc la carte tout de suite ; sans outil natif, une question courte à options numérotées : premier commentaire (linkedin-comment-writer, proposé seulement quand le post est enregistré, recommandé alors), un autre mème (boucle vers choix ou sources), un autre type d'image (flow.py stop puis linkedin-image-finder), s'arrêter là ; finir le tour et attendre la réponse (citée avec --answer) ; journal visuel seulement sur demande

## Mode `routed` · mème, routé par linkedin-image-finder (7 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start routed`

```mermaid
flowchart TD
    s_sources[["👤 1. sources et nombre<br/><small>réponse de l'auteur</small>"]]
    s_search[["2. recherche par source"]]
    s_show[["3. tableaux"]]
    s_choice[["👤 4. choix<br/><small>réponse de l'auteur</small>"]]
    s_edit["5. édition"]
    s_verify["6. contrôle de l'image"]
    s_handback[["7. retour à l'appelant"]]
    s_sources --> s_search
    s_search --> s_show
    s_show --> s_choice
    s_choice --> s_edit
    s_edit --> s_verify
    s_verify --> s_handback
    s_choice -.->|boucle depuis 4| s_search
    s_choice -.->|boucle depuis 4| s_sources
    s_verify -.->|boucle depuis 6| s_edit
    s_verify -.->|boucle depuis 6| s_choice
    s_handback -.->|boucle depuis 7| s_edit
    s_handback -.->|boucle depuis 7| s_choice
    s_handback -.->|boucle depuis 7| s_sources
```

Boucles : 4. choice vers 2. search, 1. sources ; 6. verify vers 5. edit, 4. choice ; 7. handback vers 5. edit, 4. choice, 1. sources.

1. **sources et nombre** (`sources`, obligatoire, 👤 auteur) : reprendre les sources et le nombre passés par linkedin-image-finder ou nommés par l'auteur (cités avec --answer, sans redemander) ; sinon demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), rien à lire juste avant donc la carte tout de suite ; sans outil natif, une question courte à options numérotées, deux blocs dans le même appel : sources en choix multiple (ProgrammerHumor d'abord, recommandé, puis Imgflip, pas d'option « les deux ») et nombre (3 par défaut, valable pour chaque source) ; ne jamais choisir une source à la place de l'auteur ; finir le tour et attendre
2. **recherche par source** (`search`, obligatoire) : pour chaque source cochée, charger son spécialiste (../linkedin-image-meme-programmerhumor, ../linkedin-image-meme-imgflip) en mode routed et lui passer post, mécanisme, temps, découpage, nombre, playbook et mèmes déjà utilisés (campagne, série, posts des 30 derniers jours si l'historique existe) ; le nombre vaut pour CHAQUE source, cherchée séparément, jamais complétée par l'autre ; une source qui trouve moins de candidats vérifiés en montre moins et le dit ; spécialiste absent : le dire et proposer de l'installer ou de chercher avec les règles générales
3. **tableaux** (`show`, obligatoire) : vérifier d'abord : aucun doublon entre tableaux, au plus un grand classique par tableau (sauf demande de l'auteur), aucun mème déjà utilisé ni refusé ; un tableau par source, ProgrammerHumor d'abord, titré par sa source : Vignette | Découpage | Case 1..n | Chute | Pourquoi, une vignette par mème, la recommandée marquée, visibles dans la conversation avec la directive d'affichage ; finir le tour sur « Regardez, puis dites go ou donnez votre choix » ; ne rien générer, associer ni publier pendant la recherche
4. **choix** (`choice`, obligatoire, 👤 auteur) : au tour suivant (ou sur une réponse directe), demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), rien à lire juste avant donc la carte tout de suite ; sans outil natif, une question courte à options numérotées : choisir un mème (numéroté sur les deux tableaux), plus de propositions (boucle vers recherche ou vers sources pour un nouveau nombre), mon idée, changer de sources (boucle vers sources), autre type d'image (routé : sauter édition et contrôle avec la raison « autre type demandé », puis retour à linkedin-image-finder, qui boucle vers type ; direct : flow.py stop et charger linkedin-image-finder), s'arrêter (routé : sauter édition et contrôle avec la raison « arrêté par l'auteur », puis retour à linkedin-image-finder ; direct : flow.py stop) ; attendre (cité avec --answer) ; ne jamais reproposer un mème refusé
5. **édition** (`edit`, sautable avec une raison) : préparer le mème choisi avec les outils d'image réellement disponibles, sans changer de mème : texte choisi dans les bonnes cases, une phrase courte par case (prévenir avant d'en écrire plus), chute en dernière case, mot-clé en rouge si le style de l'auteur le veut, ancien texte couvert proprement (fond assorti, bords vérifiés en taille réelle) ; si le texte reste indécis, le clarifier d'abord ; pas d'API Imgflip, crédits et filigranes gardés ; sans outil, donner texte et placement et dire que l'édition reste à faire ; mode edit : le mème et son texte viennent de l'appelant, ne pas les redemander ; sauter seulement en mode routed quand l'auteur s'est arrêté ou a demandé un autre type au choix (raison dite)
6. **contrôle de l'image** (`verify`, sautable avec une raison) : inspecter le résultat : texte exact, accents, ordre des cases, contraste, restes de l'ancien texte, débordement, lisibilité mobile ; un défaut : boucle vers édition ; montrer l'image finale avec un fichier téléchargeable ; sauter seulement si l'édition n'a pas pu être faite ou a été sautée
7. **retour à l'appelant** (`handback`, obligatoire) : routé : rendre l'image contrôlée (ou « arrêté par l'auteur », « autre type demandé ») à linkedin-image-finder, qui reprend son flow (prompt et génération sautés, enregistrement, suite) ; mode edit : rendre l'image à l'appelant (spécialiste ProgrammerHumor ou Imgflip en appel direct, linkedin-post-writer-from-image), qui reprend son propre flow ; ne poser ici ni enregistrement ni suite

## Mode `edit` · édition d'un mème déjà choisi par l'appelant (3 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start edit`

```mermaid
flowchart TD
    s_edit["1. édition"]
    s_verify["2. contrôle de l'image"]
    s_handback[["3. retour à l'appelant"]]
    s_edit --> s_verify
    s_verify --> s_handback
    s_verify -.->|boucle depuis 2| s_edit
    s_handback -.->|boucle depuis 3| s_edit
```

Boucles : 2. verify vers 1. edit ; 3. handback vers 1. edit.

1. **édition** (`edit`, sautable avec une raison) : préparer le mème choisi avec les outils d'image réellement disponibles, sans changer de mème : texte choisi dans les bonnes cases, une phrase courte par case (prévenir avant d'en écrire plus), chute en dernière case, mot-clé en rouge si le style de l'auteur le veut, ancien texte couvert proprement (fond assorti, bords vérifiés en taille réelle) ; si le texte reste indécis, le clarifier d'abord ; pas d'API Imgflip, crédits et filigranes gardés ; sans outil, donner texte et placement et dire que l'édition reste à faire ; mode edit : le mème et son texte viennent de l'appelant, ne pas les redemander ; sauter seulement en mode routed quand l'auteur s'est arrêté ou a demandé un autre type au choix (raison dite)
2. **contrôle de l'image** (`verify`, sautable avec une raison) : inspecter le résultat : texte exact, accents, ordre des cases, contraste, restes de l'ancien texte, débordement, lisibilité mobile ; un défaut : boucle vers édition ; montrer l'image finale avec un fichier téléchargeable ; sauter seulement si l'édition n'a pas pu être faite ou a été sautée
3. **retour à l'appelant** (`handback`, obligatoire) : routé : rendre l'image contrôlée (ou « arrêté par l'auteur », « autre type demandé ») à linkedin-image-finder, qui reprend son flow (prompt et génération sautés, enregistrement, suite) ; mode edit : rendre l'image à l'appelant (spécialiste ProgrammerHumor ou Imgflip en appel direct, linkedin-post-writer-from-image), qui reprend son propre flow ; ne poser ici ni enregistrement ni suite
