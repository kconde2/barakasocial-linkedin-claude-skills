# linkedin-image-finder

Workflow verrouillé de `linkedin-image-finder` : 2 modes. Page générée par `scripts/build_flow_diagrams.py` depuis `skills/linkedin-image-finder/scripts/flow.json` (ne pas la modifier à la main). Le script `scripts/flow.py` du skill refuse une étape tant que les précédentes ne sont pas faites ou sautées et affiche la ligne « Étape n/N ».

Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `full` · trouver une image pour un post (13 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start full`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Image Finder · full" as skill {
        state "1. post prêt ?" as s_ready
        state "👤 2. post faible" as s_weak
        state "3. besoin d'image" as s_need
        state "4. mécanisme" as s_mechanism
        state "👤 5. type d'image" as s_type
        state "6. propositions" as s_proposals
        state "👤 7. choix" as s_choice
        state "8. prompt final" as s_prompt
        state "9. génération" as s_generate
        state "10. contrôle de l'image" as s_verify
        state "👤 11. enregistrement" as s_save
        state "👤 12. association de l'image" as s_attach
        state "👤 13. suite" as s_next
        [*] --> s_ready
        s_ready --> s_weak
        s_weak --> s_need
        s_need --> s_mechanism
        s_mechanism --> s_type
        s_type --> s_proposals
        s_proposals --> s_choice
        s_choice --> s_prompt
        s_prompt --> s_generate
        s_generate --> s_verify
        s_verify --> s_save
        s_save --> s_attach
        s_attach --> s_next
        s_proposals --> s_type : boucle
        s_choice --> s_proposals : boucle
        s_choice --> s_type : boucle
        s_choice --> s_mechanism : boucle
        s_generate --> s_prompt : boucle
        s_generate --> s_choice : boucle
        s_verify --> s_generate : boucle
        s_verify --> s_prompt : boucle
        s_verify --> s_choice : boucle
        s_verify --> s_proposals : boucle
        s_save --> s_prompt : boucle
        s_save --> s_choice : boucle
        s_save --> s_proposals : boucle
        s_save --> s_type : boucle
        s_save --> s_mechanism : boucle
        s_attach --> s_prompt : boucle
        s_attach --> s_choice : boucle
        s_attach --> s_proposals : boucle
        s_attach --> s_type : boucle
        s_next --> s_proposals : boucle
        s_next --> s_type : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Comment Writer" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    suite --> skill : Une autre image (retour à 6. propositions)
    suite --> skill : Un autre type d'image (retour à 5. type d'image)
    suite --> [*] : Arrêter ici
    class s_ready,s_weak,s_mechanism,s_type,s_proposals,s_choice,s_prompt,s_generate,s_verify,s_save,s_attach optional
```

Boucles : 6. proposals vers 5. type ; 7. choice vers 6. proposals, 5. type, 4. mechanism ; 9. generate vers 8. prompt, 7. choice ; 10. verify vers 9. generate, 8. prompt, 7. choice, 6. proposals ; 11. save vers 8. prompt, 7. choice, 6. proposals, 5. type, 4. mechanism ; 12. attach vers 8. prompt, 7. choice, 6. proposals, 5. type ; 13. next vers 6. proposals, 5. type.

1. **post prêt ?** (`ready`, sautable avec une raison) : tableau de contrôle rapide (quelqu'un face au lecteur, chute, une idée, liste ou promotion, enjeu ou chiffre concret, qui parle ; taux du playbook si disponible ; statut), puis la correction la plus utile ; signaler lien externe ou ton promotionnel ; ne jamais réécrire le post ; pour un diagnostic complet, suggérer linkedin-post-analyzer s'il est installé
2. **post faible** (`weak`, sautable avec une raison, 👤 auteur, sautable sans citation si la condition est remplie) : post faible : le dire sous le tableau de contrôle et demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant ; une réponse directe (numéro, nom, choix) vaut réponse, ne pas redemander ; sans outil natif, une question courte à options numérotées : renforcer avec linkedin-post-writer (recommandé : flow.py stop puis charger ce skill), continuer quand même, s'arrêter (flow.py stop) ; ne pas continuer sans le choix de l'auteur (cité avec --answer) ; post prêt : sauter sans citation avec la raison « post prêt »
3. **besoin d'image** (`need`, obligatoire) : décider en une ligne : utile (la chute se voit), facultative (réplique qui ne marche qu'à la lecture) ou nuisible (l'image répète le texte ou divise l'attention) ; aucune image utile : le dire, sauter mécanisme, type, propositions, choix, prompt, génération et contrôle avec la raison « pas d'image utile », puis à l'enregistrement proposer, mode full : enregistrer le post seul en brouillon, une image quand même (boucle vers mécanisme), s'arrêter ; mode routed (l'appelant a déjà posé l'enregistrement) : une image quand même (boucle vers mécanisme) ou pas d'image (enregistrement et association sautés, retour à l'appelant « pas d'image »)
4. **mécanisme** (`mechanism`, sautable avec une raison) : dire le mécanisme en une ligne (situation reconnaissable et chute), lire le playbook visuel s'il existe (hypothèses, Winning layouts par défaut), sauf pour une photo sans légende ou un montage au format imposé, choisir soi-même le découpage en cases selon les temps du post et l'annoncer en une ligne, sans question de découpage ; sauter seulement quand aucune image n'est utile
5. **type d'image** (`type`, sautable avec une raison, 👤 auteur, sautable sans citation si la condition est remplie) : recommander un type (mème, Photo contextuelle, infographie, image générée, mixte, pas d'image) avec sa raison en une ligne et la ligne du playbook qui s'applique (Mode: proven only : types confirmés seulement), montrer tous les types ; dans le même appel, trois blocs séparés : type, sources si Mème (ProgrammerHumor d'abord, recommandé, puis Imgflip, Visages humains et Montage légendé (une source nommée fixe aussi le type Mème ; ne demander que les choix manquants), choix multiple, pas d'option « les deux »), nombre de propositions (3 par défaut, valable pour chaque source) ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), la ligne de mécanisme et de découpage reprise dans l'en-tête de la carte (sinon repliée) donc la carte tout de suite ; sans outil natif, une question courte à options numérotées ; Photo contextuelle : photo réelle sans légende, sans bloc de sources de mèmes ; un type déjà nommé par l'auteur se cite sans redemander ; attendre (cité avec --answer) ; « pas d'image » choisi : sauter la suite jusqu'au contrôle comme pour une image inutile ; sauter sans citation seulement quand le besoin a conclu « pas d'image utile »
6. **propositions** (`proposals`, sautable avec une raison) : Mème, Photo contextuelle ou Infographie : charger le spécialiste (../linkedin-image-meme, ../linkedin-image-photo ou ../linkedin-image-infographic) en mode routed et suivre son propre flow en lui passant post, mécanisme, temps, découpage, nombre, sources, playbook, id du brouillon s'il existe ; il montre ses propositions, demande le choix et rend l'image (ou « autre type » : boucle vers type) ; image générée : le nombre demandé de directions (découpage, mise en page, style de rendu nommé par l'auteur ou recommandé avec 2 alternatives dans le même tableau, texte exact par case, chute en dernière case, pourquoi) ; Mixte : une proposition par type, même tableau ; Photo contextuelle : tableau de vraies vignettes avec source, droits et pertinence, sans texte ajouté ni maquette ; sinon toujours en tableau Vignette | Découpage | Case 1..n | Chute | Pourquoi, maquettes visibles dans la conversation avec la directive d'affichage ; finir le tour sur « Regardez, puis dites go ou donnez votre choix » ; jamais une option déjà refusée
7. **choix** (`choice`, sautable avec une raison, 👤 auteur, sautable sans citation si la condition est remplie) : au tour suivant (ou sur une réponse directe), demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), rien à lire juste avant donc la carte tout de suite ; sans outil natif, une question courte à options numérotées : choisir (la recommandée d'abord), plus (boucle vers propositions, nouveau nombre possible), mon idée (en faire une direction), changer de type ou de style (boucle vers type), retour (boucle vers mécanisme), s'arrêter (mode full : flow.py stop ; mode routed : sauter prompt, génération, contrôle, enregistrement et association avec la raison « arrêté par l'auteur », puis retour à l'appelant) ; attendre (cité avec --answer ; spécialiste : citer le choix fait dans son flow) ; ne pas choisir veut dire qu'aucune ne convient : reproposer les sorties ; sauter sans citation seulement quand il n'y a pas d'image
8. **prompt final** (`prompt`, sautable avec une raison) : image générée : un prompt complet découpé en cases (squelette des cases, texte exact, mot-clé en rouge, chute en dernière case plus grande, ligne de style, 4:5 vertical, ce qui ne doit pas apparaître) dans un bloc copiable ; proposer la sortie « même prompt, autre style » (boucle vers prompt) ; sauter si le spécialiste l'a fait ou s'il n'y a pas d'image
9. **génération** (`generate`, sautable avec une raison) : générer seulement si un outil de génération est réellement disponible et montrer l'image ; sinon dire clairement que cet agent ne peut pas générer et remettre le prompt ; ne jamais prétendre qu'une image a été générée ; ne pas envoyer le post à un service non choisi ; sauter si le spécialiste l'a fait ou s'il n'y a pas d'image
10. **contrôle de l'image** (`verify`, sautable avec une raison) : Photo contextuelle : vérifier origine, contexte et droits sans imposer de cases ; Montage légendé : sujets différents possibles ; sinon inspecter l'image produite ou fournie : texte exact et accents, séparations et ordre des cases, chute dans la dernière case lisible sur mobile, même personnage d'une case à l'autre, rien de coupé ni de débordant, pas de logo ; vérifier le fichier téléchargé ; une correction ciblée par défaut (boucle vers génération ou prompt) ; montrer l'image validée ; sauter s'il n'y a aucune image (prompt remis, pas d'image) ou si le spécialiste l'a déjà contrôlée
11. **enregistrement** (`save`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : Avant tout transfert du visuel exact affiché : image fournie ou licence compatible et droits inconnus sans justificatif ; garder les crédits ; usage interdit ou incompatible : écarter et proposer une alternative ; jamais d'aperçu privé. Droits inconnus : afficher en gras à côté du visuel : \*\*Les droits de réutilisation de cette image n'ont pas pu être vérifiés. Il vous appartient de vérifier que vous pouvez l'utiliser.\*\* Dans la question normale d'envoi : continuer malgré l'incertitude, changer ou annuler. Seul le choix explicite de continuer permet le transfert, sans validation supplémentaire des droits. demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant ; une réponse directe (numéro, nom, choix) vaut réponse, ne pas redemander ; sans outil natif, une question courte à options numérotées (l'image validée vient d'être montrée ; Visages humains, Photo contextuelle et Montage légendé : mêmes règles de transfert) : enregistrer le post et cette image en brouillon dans BarakaSocial (recommandé si un connecteur est disponible et autorisé ; mode routed : l'image va sur le brouillon de l'appelant), une autre proposition ou une autre image (boucle vers choix, propositions ou type), pas d'image finalement (mode full : enregistrer le post seul ; mode routed : retour à l'appelant sans image), s'arrêter là ; sans image, mode full : enregistrer le post seul, une image quand même (boucle vers mécanisme), s'arrêter là ; sans image, mode routed : une image quand même (boucle vers mécanisme) ou pas d'image ; s'arrêter là : mode full : flow.py stop ; mode routed : sauter enregistrement et association avec la raison « arrêté par l'auteur » puis retour à l'appelant ; seulement sur un oui donné après cette question (cité avec --answer) : brouillon sans date, jamais programmé ni publié ; si un brouillon existe déjà (id transmis par l'appelant ou enregistré plus tôt), ne pas en créer un autre : y envoyer l'image ; envoyer l'image par l'upload du connecteur, montrer l'aperçu et finir le tour sur « Regardez l'aperçu, puis dites oui pour l'associer » ; refus : sauter avec sa réponse citée ; pas de connecteur BarakaSocial : sauter sans citation avec la raison « pas de connecteur », remettre le texte et le fichier (ou le prompt) et dire que rien n'est enregistré
12. **association de l'image** (`attach`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : Ajout direct autorisé via attach_approved_images : vérifier le résultat puis done attach --receipt sans réutiliser un oui ; si une décision est requise, arrêter et montrer le nouvel aperçu. Parcours historique : Visages humains, Photo contextuelle et Montage légendé : respecter l'accord d'envoi sur le fichier inchangé, jamais un aperçu privé ; vérifier le fichier associé sur le bon brouillon avec get_post_images ; Visages humains seulement : human.py record uniquement après association vérifiée par get_post_images ; l'auteur a vu l'aperçu envoyé et dit oui explicitement après l'aperçu (cité avec --answer, un message reçu depuis l'enregistrement) : confirmer l'image (mode add quand le post n'a pas de média, remplacement seulement sur son choix explicite) ; rapporter ce qui est enregistré (id du brouillon, image associée ou non) ; refus : sauter avec sa réponse citée ; enregistrement sauté ou aucune image envoyée : sauter sans citation avec cette raison
13. **suite** (`next`, obligatoire, 👤 auteur) : demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), rien à lire juste avant donc la carte tout de suite ; sans outil natif, une question courte à options numérotées : premier commentaire (linkedin-comment-writer, proposé seulement quand le post est enregistré, recommandé alors), une autre image (boucle vers type ou propositions), s'arrêter là ; finir le tour et attendre la réponse (citée avec --answer) ; journal visuel seulement sur demande ; suites déclarées dans flow.json (choices) : les écrire à la fin du message avec flow.py offer \<ids\> (la recommandée en premier, seulement celles qui ont du sens), puis valider avec flow.py done next --choice \<id ou numéro\> --answer « ses mots » ; go n'est pas un choix (il ouvre la carte) ; un retour déclaré passe par --choice, le script revient lui-même à l'étape ; aucune autre suite

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer`
- `other` · Une autre image : retour à l'étape `proposals`
- `type` · Un autre type d'image : retour à l'étape `type`
- `stop` · Arrêter ici : fin du parcours

## Mode `routed` · image pour un post déjà relu, appelée par une autre skill (11 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start routed`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Image Finder · routed" as skill {
        state "1. besoin d'image" as s_need
        state "2. mécanisme" as s_mechanism
        state "👤 3. type d'image" as s_type
        state "4. propositions" as s_proposals
        state "👤 5. choix" as s_choice
        state "6. prompt final" as s_prompt
        state "7. génération" as s_generate
        state "8. contrôle de l'image" as s_verify
        state "👤 9. enregistrement" as s_save
        state "👤 10. association de l'image" as s_attach
        state "11. retour à l'appelant" as s_handback
        [*] --> s_need
        s_need --> s_mechanism
        s_mechanism --> s_type
        s_type --> s_proposals
        s_proposals --> s_choice
        s_choice --> s_prompt
        s_prompt --> s_generate
        s_generate --> s_verify
        s_verify --> s_save
        s_save --> s_attach
        s_attach --> s_handback
        s_proposals --> s_type : boucle
        s_choice --> s_proposals : boucle
        s_choice --> s_type : boucle
        s_choice --> s_mechanism : boucle
        s_generate --> s_prompt : boucle
        s_generate --> s_choice : boucle
        s_verify --> s_generate : boucle
        s_verify --> s_prompt : boucle
        s_verify --> s_choice : boucle
        s_verify --> s_proposals : boucle
        s_save --> s_prompt : boucle
        s_save --> s_choice : boucle
        s_save --> s_proposals : boucle
        s_save --> s_type : boucle
        s_save --> s_mechanism : boucle
        s_attach --> s_prompt : boucle
        s_attach --> s_choice : boucle
        s_attach --> s_proposals : boucle
        s_attach --> s_type : boucle
        s_handback --> s_proposals : boucle
        s_handback --> s_type : boucle
        s_handback --> [*]
    }
    [*] --> skill
    skill --> [*]
    class s_mechanism,s_type,s_proposals,s_choice,s_prompt,s_generate,s_verify,s_save,s_attach optional
```

Boucles : 4. proposals vers 3. type ; 5. choice vers 4. proposals, 3. type, 2. mechanism ; 7. generate vers 6. prompt, 5. choice ; 8. verify vers 7. generate, 6. prompt, 5. choice, 4. proposals ; 9. save vers 6. prompt, 5. choice, 4. proposals, 3. type, 2. mechanism ; 10. attach vers 6. prompt, 5. choice, 4. proposals, 3. type ; 11. handback vers 4. proposals, 3. type.

1. **besoin d'image** (`need`, obligatoire) : décider en une ligne : utile (la chute se voit), facultative (réplique qui ne marche qu'à la lecture) ou nuisible (l'image répète le texte ou divise l'attention) ; aucune image utile : le dire, sauter mécanisme, type, propositions, choix, prompt, génération et contrôle avec la raison « pas d'image utile », puis à l'enregistrement proposer, mode full : enregistrer le post seul en brouillon, une image quand même (boucle vers mécanisme), s'arrêter ; mode routed (l'appelant a déjà posé l'enregistrement) : une image quand même (boucle vers mécanisme) ou pas d'image (enregistrement et association sautés, retour à l'appelant « pas d'image »)
2. **mécanisme** (`mechanism`, sautable avec une raison) : dire le mécanisme en une ligne (situation reconnaissable et chute), lire le playbook visuel s'il existe (hypothèses, Winning layouts par défaut), sauf pour une photo sans légende ou un montage au format imposé, choisir soi-même le découpage en cases selon les temps du post et l'annoncer en une ligne, sans question de découpage ; sauter seulement quand aucune image n'est utile
3. **type d'image** (`type`, sautable avec une raison, 👤 auteur, sautable sans citation si la condition est remplie) : recommander un type (mème, Photo contextuelle, infographie, image générée, mixte, pas d'image) avec sa raison en une ligne et la ligne du playbook qui s'applique (Mode: proven only : types confirmés seulement), montrer tous les types ; dans le même appel, trois blocs séparés : type, sources si Mème (ProgrammerHumor d'abord, recommandé, puis Imgflip, Visages humains et Montage légendé (une source nommée fixe aussi le type Mème ; ne demander que les choix manquants), choix multiple, pas d'option « les deux »), nombre de propositions (3 par défaut, valable pour chaque source) ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), la ligne de mécanisme et de découpage reprise dans l'en-tête de la carte (sinon repliée) donc la carte tout de suite ; sans outil natif, une question courte à options numérotées ; Photo contextuelle : photo réelle sans légende, sans bloc de sources de mèmes ; un type déjà nommé par l'auteur se cite sans redemander ; attendre (cité avec --answer) ; « pas d'image » choisi : sauter la suite jusqu'au contrôle comme pour une image inutile ; sauter sans citation seulement quand le besoin a conclu « pas d'image utile »
4. **propositions** (`proposals`, sautable avec une raison) : Mème, Photo contextuelle ou Infographie : charger le spécialiste (../linkedin-image-meme, ../linkedin-image-photo ou ../linkedin-image-infographic) en mode routed et suivre son propre flow en lui passant post, mécanisme, temps, découpage, nombre, sources, playbook, id du brouillon s'il existe ; il montre ses propositions, demande le choix et rend l'image (ou « autre type » : boucle vers type) ; image générée : le nombre demandé de directions (découpage, mise en page, style de rendu nommé par l'auteur ou recommandé avec 2 alternatives dans le même tableau, texte exact par case, chute en dernière case, pourquoi) ; Mixte : une proposition par type, même tableau ; Photo contextuelle : tableau de vraies vignettes avec source, droits et pertinence, sans texte ajouté ni maquette ; sinon toujours en tableau Vignette | Découpage | Case 1..n | Chute | Pourquoi, maquettes visibles dans la conversation avec la directive d'affichage ; finir le tour sur « Regardez, puis dites go ou donnez votre choix » ; jamais une option déjà refusée
5. **choix** (`choice`, sautable avec une raison, 👤 auteur, sautable sans citation si la condition est remplie) : au tour suivant (ou sur une réponse directe), demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), rien à lire juste avant donc la carte tout de suite ; sans outil natif, une question courte à options numérotées : choisir (la recommandée d'abord), plus (boucle vers propositions, nouveau nombre possible), mon idée (en faire une direction), changer de type ou de style (boucle vers type), retour (boucle vers mécanisme), s'arrêter (mode full : flow.py stop ; mode routed : sauter prompt, génération, contrôle, enregistrement et association avec la raison « arrêté par l'auteur », puis retour à l'appelant) ; attendre (cité avec --answer ; spécialiste : citer le choix fait dans son flow) ; ne pas choisir veut dire qu'aucune ne convient : reproposer les sorties ; sauter sans citation seulement quand il n'y a pas d'image
6. **prompt final** (`prompt`, sautable avec une raison) : image générée : un prompt complet découpé en cases (squelette des cases, texte exact, mot-clé en rouge, chute en dernière case plus grande, ligne de style, 4:5 vertical, ce qui ne doit pas apparaître) dans un bloc copiable ; proposer la sortie « même prompt, autre style » (boucle vers prompt) ; sauter si le spécialiste l'a fait ou s'il n'y a pas d'image
7. **génération** (`generate`, sautable avec une raison) : générer seulement si un outil de génération est réellement disponible et montrer l'image ; sinon dire clairement que cet agent ne peut pas générer et remettre le prompt ; ne jamais prétendre qu'une image a été générée ; ne pas envoyer le post à un service non choisi ; sauter si le spécialiste l'a fait ou s'il n'y a pas d'image
8. **contrôle de l'image** (`verify`, sautable avec une raison) : Photo contextuelle : vérifier origine, contexte et droits sans imposer de cases ; Montage légendé : sujets différents possibles ; sinon inspecter l'image produite ou fournie : texte exact et accents, séparations et ordre des cases, chute dans la dernière case lisible sur mobile, même personnage d'une case à l'autre, rien de coupé ni de débordant, pas de logo ; vérifier le fichier téléchargé ; une correction ciblée par défaut (boucle vers génération ou prompt) ; montrer l'image validée ; sauter s'il n'y a aucune image (prompt remis, pas d'image) ou si le spécialiste l'a déjà contrôlée
9. **enregistrement** (`save`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : Avant tout transfert du visuel exact affiché : image fournie ou licence compatible et droits inconnus sans justificatif ; garder les crédits ; usage interdit ou incompatible : écarter et proposer une alternative ; jamais d'aperçu privé. Droits inconnus : afficher en gras à côté du visuel : \*\*Les droits de réutilisation de cette image n'ont pas pu être vérifiés. Il vous appartient de vérifier que vous pouvez l'utiliser.\*\* Dans la question normale d'envoi : continuer malgré l'incertitude, changer ou annuler. Seul le choix explicite de continuer permet le transfert, sans validation supplémentaire des droits. demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant ; une réponse directe (numéro, nom, choix) vaut réponse, ne pas redemander ; sans outil natif, une question courte à options numérotées (l'image validée vient d'être montrée ; Visages humains, Photo contextuelle et Montage légendé : mêmes règles de transfert) : enregistrer le post et cette image en brouillon dans BarakaSocial (recommandé si un connecteur est disponible et autorisé ; mode routed : l'image va sur le brouillon de l'appelant), une autre proposition ou une autre image (boucle vers choix, propositions ou type), pas d'image finalement (mode full : enregistrer le post seul ; mode routed : retour à l'appelant sans image), s'arrêter là ; sans image, mode full : enregistrer le post seul, une image quand même (boucle vers mécanisme), s'arrêter là ; sans image, mode routed : une image quand même (boucle vers mécanisme) ou pas d'image ; s'arrêter là : mode full : flow.py stop ; mode routed : sauter enregistrement et association avec la raison « arrêté par l'auteur » puis retour à l'appelant ; seulement sur un oui donné après cette question (cité avec --answer) : brouillon sans date, jamais programmé ni publié ; si un brouillon existe déjà (id transmis par l'appelant ou enregistré plus tôt), ne pas en créer un autre : y envoyer l'image ; envoyer l'image par l'upload du connecteur, montrer l'aperçu et finir le tour sur « Regardez l'aperçu, puis dites oui pour l'associer » ; refus : sauter avec sa réponse citée ; pas de connecteur BarakaSocial : sauter sans citation avec la raison « pas de connecteur », remettre le texte et le fichier (ou le prompt) et dire que rien n'est enregistré
10. **association de l'image** (`attach`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : Ajout direct autorisé via attach_approved_images : vérifier le résultat puis done attach --receipt sans réutiliser un oui ; si une décision est requise, arrêter et montrer le nouvel aperçu. Parcours historique : Visages humains, Photo contextuelle et Montage légendé : respecter l'accord d'envoi sur le fichier inchangé, jamais un aperçu privé ; vérifier le fichier associé sur le bon brouillon avec get_post_images ; Visages humains seulement : human.py record uniquement après association vérifiée par get_post_images ; l'auteur a vu l'aperçu envoyé et dit oui explicitement après l'aperçu (cité avec --answer, un message reçu depuis l'enregistrement) : confirmer l'image (mode add quand le post n'a pas de média, remplacement seulement sur son choix explicite) ; rapporter ce qui est enregistré (id du brouillon, image associée ou non) ; refus : sauter avec sa réponse citée ; enregistrement sauté ou aucune image envoyée : sauter sans citation avec cette raison
11. **retour à l'appelant** (`handback`, obligatoire) : rendre à la skill appelante (linkedin-post-writer, ses spécialistes, linkedin-post-analyzer, linkedin-takeaway-line) ce qui est fait : image associée ou non, id du brouillon, pas d'image ou arrêté par l'auteur ; toujours, même après un arrêt ou un refus ; elle reprend son propre flow et pose la suite (premier commentaire, analyse...) ; ne pas poser de question de suite ici ; transmettre avec chaque visuel les sources, crédits, statut des droits et restrictions, même après retouche
