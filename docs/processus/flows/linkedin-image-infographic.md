# linkedin-image-infographic

Workflow verrouillé de `linkedin-image-infographic` : 2 modes. Page générée par `scripts/build_flow_diagrams.py` depuis `skills/linkedin-image-infographic/scripts/flow.json` (ne pas la modifier à la main). Le script `scripts/flow.py` du skill refuse une étape tant que les précédentes ne sont pas faites ou sautées et affiche la ligne « Étape n/N ».

Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `direct` · infographie, appel direct (10 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start direct`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Image Infographic · direct" as skill {
        state "1. entrées" as s_inputs
        state "👤 2. variante et nombre" as s_variant
        state "3. propositions" as s_proposals
        state "👤 4. choix" as s_choice
        state "5. prompt final" as s_prompt
        state "6. génération" as s_generate
        state "7. contrôle de l'image" as s_verify
        state "👤 8. enregistrement" as s_save
        state "👤 9. association de l'image" as s_attach
        state "👤 10. suite" as s_next
        [*] --> s_inputs
        s_inputs --> s_variant
        s_variant --> s_proposals
        s_proposals --> s_choice
        s_choice --> s_prompt
        s_prompt --> s_generate
        s_generate --> s_verify
        s_verify --> s_save
        s_save --> s_attach
        s_attach --> s_next
        s_choice --> s_proposals : boucle
        s_choice --> s_variant : boucle
        s_verify --> s_generate : boucle
        s_verify --> s_prompt : boucle
        s_verify --> s_choice : boucle
        s_save --> s_prompt : boucle
        s_save --> s_choice : boucle
        s_save --> s_proposals : boucle
        s_save --> s_variant : boucle
        s_attach --> s_prompt : boucle
        s_attach --> s_choice : boucle
        s_next --> s_choice : boucle
        s_next --> s_variant : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Comment Writer" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    suite --> skill : Une autre infographie (retour à 4. choix)
    suite --> skill : Une autre variante (retour à 2. variante et nombre)
    state "Image Finder" as k_image_finder
    suite --> k_image_finder : Un autre type d'image (Image Finder)
    suite --> [*] : Arrêter ici
    class s_prompt,s_generate,s_verify,s_save,s_attach optional
```

Boucles : 4. choice vers 3. proposals, 2. variant ; 7. verify vers 6. generate, 5. prompt, 4. choice ; 8. save vers 5. prompt, 4. choice, 3. proposals, 2. variant ; 9. attach vers 5. prompt, 4. choice ; 10. next vers 4. choice, 2. variant.

1. **entrées** (`inputs`, obligatoire) : routé : reprendre post, mécanisme, temps, découpage, ton, nombre, playbook et contraintes sans redemander ; direct : le post fourni (le demander ou le lire par un connecteur autorisé) ; ne pas refaire le contrôle « post prêt » (le proposer à linkedin-image-finder ou linkedin-post-analyzer si l'auteur le demande) ; lire le playbook visuel (lignes sur les infographies, Mode: proven only, Winning layouts) s'il existe
2. **variante et nombre** (`variant`, obligatoire, 👤 auteur) : recommander une variante (comparaison, avant/après, 2 cases empilées, grille 2×2, iceberg) avec sa raison en une ligne et la ligne du playbook ; découpage choisi selon les temps du post sans question ; demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), rien à lire juste avant donc la carte tout de suite ; sans outil natif, une question courte à options numérotées, deux blocs dans le même appel : variante (la recommandée d'abord) et nombre (3 par défaut) ; une variante ou un nombre déjà donnés se citent sans redemander ; avant une liste, une checklist, un tutoriel, une infographie sans chute ou un brouillon trop chargé, avertir en une ligne par défaut (preuve du playbook si elle existe ; pas d'avertissement pour un cas que le playbook visuel confirme pour l'auteur) et continuer si l'auteur le veut ; attendre (cité avec --answer)
3. **propositions** (`proposals`, obligatoire) : le nombre demandé de brouillons en tableau Vignette | Découpage | Case 1..n | Chute | Pourquoi, maquettes visibles (Pillow, HTML/CSS, SVG, sinon croquis texte) avec la directive d'affichage ; seulement les faits et chiffres du post ou fournis avec source, jamais inventés (sinon un espace réservé visible et la question du vrai chiffre et de sa source) ; chaque brouillon finit par une chute en gros en bas ; angles ou variantes variés ; jamais un brouillon refusé ; finir le tour sur « Regardez, puis dites go ou donnez votre choix »
4. **choix** (`choice`, obligatoire, 👤 auteur) : au tour suivant (ou sur une réponse directe), demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), rien à lire juste avant donc la carte tout de suite ; sans outil natif, une question courte à options numérotées : choisir un brouillon (texte modifiable dans la réponse), plus (boucle vers propositions, nouveau nombre possible), changer de variante (boucle vers variante), autre type d'image (routé : sauter prompt, génération et contrôle avec la raison « autre type demandé », puis retour à linkedin-image-finder, qui boucle vers type ; direct : flow.py stop et charger linkedin-image-finder), s'arrêter (routé : sauter prompt, génération et contrôle avec la raison « arrêté par l'auteur », puis retour à linkedin-image-finder ; direct : flow.py stop) ; attendre (cité avec --answer) ; ne pas choisir veut dire qu'aucun ne convient : reproposer les sorties
5. **prompt final** (`prompt`, sautable avec une raison) : vérifier d'abord qu'aucun espace réservé ne reste : sinon demander le vrai chiffre et sa source, finir le tour et attendre ; puis un prompt complet dans un bloc copiable, découpé en cases (squelette de la variante, texte exact, mot-clé en rouge, chute en dernière case), style maison par défaut (fond blanc, texte noir, accents rouges, 4:5 1080×1350, pas de logo ni de marque), jamais copié d'une autre infographie ; sauter seulement en mode routed quand l'auteur s'est arrêté ou a demandé un autre type au choix (raison dite)
6. **génération** (`generate`, sautable avec une raison) : générer seulement si un outil de génération est réellement disponible et montrer l'image ; sinon dire clairement que cet agent ne peut pas générer et remettre le prompt ; ne jamais prétendre qu'une image a été générée ; ne pas envoyer le post à un service non choisi ; sauter seulement en mode routed quand l'auteur s'est arrêté ou a demandé un autre type au choix (raison dite)
7. **contrôle de l'image** (`verify`, sautable avec une raison) : inspecter l'image produite ou fournie : texte exact et accents, accents rouges prévus, séparations et ordre des cases, chute lisible sur mobile en bas, rien de coupé, pas de logo ; vérifier le fichier téléchargé ; une correction ciblée par défaut (boucle vers prompt ou génération) ; montrer l'image validée ; sauter seulement s'il n'y a aucune image (prompt remis ou arrêt au choix en mode routed)
8. **enregistrement** (`save`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : Avant tout transfert du visuel exact affiché : image fournie ou licence compatible et droits inconnus sans justificatif ; garder les crédits ; usage interdit ou incompatible : écarter et proposer une alternative ; jamais d'aperçu privé. Droits inconnus : afficher en gras à côté du visuel : \*\*Les droits de réutilisation de cette image n'ont pas pu être vérifiés. Il vous appartient de vérifier que vous pouvez l'utiliser.\*\* Dans la question normale d'envoi : continuer malgré l'incertitude, changer ou annuler. Seul le choix explicite de continuer permet le transfert, sans validation supplémentaire des droits. demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant ; une réponse directe (numéro, nom, choix) vaut réponse, ne pas redemander ; sans outil natif, une question courte à options numérotées (l'image validée vient d'être montrée) : enregistrer le post et cette infographie en brouillon dans BarakaSocial (recommandé si un connecteur est disponible et autorisé), un autre brouillon ou une retouche (boucle vers prompt, choix, propositions ou variante), s'arrêter là (flow.py stop) ; seulement sur un oui donné après cette question (cité avec --answer) : brouillon sans date, jamais programmé ni publié ; si un brouillon existe déjà (id transmis par l'appelant ou enregistré plus tôt), ne pas en créer un autre : y envoyer l'image ; envoyer l'image par l'upload du connecteur, montrer l'aperçu et finir le tour sur « Regardez l'aperçu, puis dites oui pour l'associer » ; refus : sauter avec sa réponse citée ; pas de connecteur BarakaSocial : sauter sans citation avec la raison « pas de connecteur », remettre le texte et le fichier (ou le prompt) et dire que rien n'est enregistré
9. **association de l'image** (`attach`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : Ajout direct autorisé via attach_approved_images : vérifier le résultat puis done attach --receipt sans réutiliser un oui ; si une décision est requise, arrêter et montrer le nouvel aperçu. Parcours historique : l'auteur a vu l'aperçu envoyé et dit oui explicitement après l'aperçu (cité avec --answer, un message reçu depuis l'enregistrement) : confirmer l'image (mode add quand le post n'a pas de média, remplacement seulement sur son choix explicite) ; rapporter ce qui est enregistré (id du brouillon, image associée ou non) ; refus : sauter avec sa réponse citée ; enregistrement sauté ou aucune image envoyée : sauter sans citation avec cette raison ; vérifier avec get_post_images sur le brouillon exact avant tout historique
10. **suite** (`next`, obligatoire, 👤 auteur) : demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), rien à lire juste avant donc la carte tout de suite ; sans outil natif, une question courte à options numérotées : premier commentaire (linkedin-comment-writer, proposé seulement quand le post est enregistré, recommandé alors), une autre infographie (boucle vers choix ou variante), un autre type d'image (flow.py stop puis linkedin-image-finder), s'arrêter là ; finir le tour et attendre la réponse (citée avec --answer) ; journal visuel seulement sur demande ; suites déclarées dans flow.json (choices) : les écrire à la fin du message avec flow.py offer \<ids\> (la recommandée en premier, seulement celles qui ont du sens), puis valider avec flow.py done next --choice \<id ou numéro\> --answer « ses mots » ; go n'est pas un choix (il ouvre la carte) ; un retour déclaré passe par --choice, le script revient lui-même à l'étape ; aucune autre suite

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer`
- `other` · Une autre infographie : retour à l'étape `choice`
- `variant` · Une autre variante : retour à l'étape `variant`
- `type` · Un autre type d'image (Image Finder) : passe la main à `linkedin-image-finder`
- `stop` · Arrêter ici : fin du parcours

## Mode `routed` · infographie, routée par linkedin-image-finder (8 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start routed`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Image Infographic · routed" as skill {
        state "1. entrées" as s_inputs
        state "👤 2. variante et nombre" as s_variant
        state "3. propositions" as s_proposals
        state "👤 4. choix" as s_choice
        state "5. prompt final" as s_prompt
        state "6. génération" as s_generate
        state "7. contrôle de l'image" as s_verify
        state "8. retour au routeur" as s_handback
        [*] --> s_inputs
        s_inputs --> s_variant
        s_variant --> s_proposals
        s_proposals --> s_choice
        s_choice --> s_prompt
        s_prompt --> s_generate
        s_generate --> s_verify
        s_verify --> s_handback
        s_choice --> s_proposals : boucle
        s_choice --> s_variant : boucle
        s_verify --> s_generate : boucle
        s_verify --> s_prompt : boucle
        s_verify --> s_choice : boucle
        s_handback --> s_prompt : boucle
        s_handback --> s_choice : boucle
        s_handback --> s_variant : boucle
        s_handback --> [*]
    }
    [*] --> skill
    skill --> [*]
    class s_prompt,s_generate,s_verify optional
```

Boucles : 4. choice vers 3. proposals, 2. variant ; 7. verify vers 6. generate, 5. prompt, 4. choice ; 8. handback vers 5. prompt, 4. choice, 2. variant.

1. **entrées** (`inputs`, obligatoire) : routé : reprendre post, mécanisme, temps, découpage, ton, nombre, playbook et contraintes sans redemander ; direct : le post fourni (le demander ou le lire par un connecteur autorisé) ; ne pas refaire le contrôle « post prêt » (le proposer à linkedin-image-finder ou linkedin-post-analyzer si l'auteur le demande) ; lire le playbook visuel (lignes sur les infographies, Mode: proven only, Winning layouts) s'il existe
2. **variante et nombre** (`variant`, obligatoire, 👤 auteur) : recommander une variante (comparaison, avant/après, 2 cases empilées, grille 2×2, iceberg) avec sa raison en une ligne et la ligne du playbook ; découpage choisi selon les temps du post sans question ; demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), rien à lire juste avant donc la carte tout de suite ; sans outil natif, une question courte à options numérotées, deux blocs dans le même appel : variante (la recommandée d'abord) et nombre (3 par défaut) ; une variante ou un nombre déjà donnés se citent sans redemander ; avant une liste, une checklist, un tutoriel, une infographie sans chute ou un brouillon trop chargé, avertir en une ligne par défaut (preuve du playbook si elle existe ; pas d'avertissement pour un cas que le playbook visuel confirme pour l'auteur) et continuer si l'auteur le veut ; attendre (cité avec --answer)
3. **propositions** (`proposals`, obligatoire) : le nombre demandé de brouillons en tableau Vignette | Découpage | Case 1..n | Chute | Pourquoi, maquettes visibles (Pillow, HTML/CSS, SVG, sinon croquis texte) avec la directive d'affichage ; seulement les faits et chiffres du post ou fournis avec source, jamais inventés (sinon un espace réservé visible et la question du vrai chiffre et de sa source) ; chaque brouillon finit par une chute en gros en bas ; angles ou variantes variés ; jamais un brouillon refusé ; finir le tour sur « Regardez, puis dites go ou donnez votre choix »
4. **choix** (`choice`, obligatoire, 👤 auteur) : au tour suivant (ou sur une réponse directe), demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), rien à lire juste avant donc la carte tout de suite ; sans outil natif, une question courte à options numérotées : choisir un brouillon (texte modifiable dans la réponse), plus (boucle vers propositions, nouveau nombre possible), changer de variante (boucle vers variante), autre type d'image (routé : sauter prompt, génération et contrôle avec la raison « autre type demandé », puis retour à linkedin-image-finder, qui boucle vers type ; direct : flow.py stop et charger linkedin-image-finder), s'arrêter (routé : sauter prompt, génération et contrôle avec la raison « arrêté par l'auteur », puis retour à linkedin-image-finder ; direct : flow.py stop) ; attendre (cité avec --answer) ; ne pas choisir veut dire qu'aucun ne convient : reproposer les sorties
5. **prompt final** (`prompt`, sautable avec une raison) : vérifier d'abord qu'aucun espace réservé ne reste : sinon demander le vrai chiffre et sa source, finir le tour et attendre ; puis un prompt complet dans un bloc copiable, découpé en cases (squelette de la variante, texte exact, mot-clé en rouge, chute en dernière case), style maison par défaut (fond blanc, texte noir, accents rouges, 4:5 1080×1350, pas de logo ni de marque), jamais copié d'une autre infographie ; sauter seulement en mode routed quand l'auteur s'est arrêté ou a demandé un autre type au choix (raison dite)
6. **génération** (`generate`, sautable avec une raison) : générer seulement si un outil de génération est réellement disponible et montrer l'image ; sinon dire clairement que cet agent ne peut pas générer et remettre le prompt ; ne jamais prétendre qu'une image a été générée ; ne pas envoyer le post à un service non choisi ; sauter seulement en mode routed quand l'auteur s'est arrêté ou a demandé un autre type au choix (raison dite)
7. **contrôle de l'image** (`verify`, sautable avec une raison) : inspecter l'image produite ou fournie : texte exact et accents, accents rouges prévus, séparations et ordre des cases, chute lisible sur mobile en bas, rien de coupé, pas de logo ; vérifier le fichier téléchargé ; une correction ciblée par défaut (boucle vers prompt ou génération) ; montrer l'image validée ; sauter seulement s'il n'y a aucune image (prompt remis ou arrêt au choix en mode routed)
8. **retour au routeur** (`handback`, obligatoire) : rendre l'infographie contrôlée (ou le prompt ou « arrêté par l'auteur », « autre type demandé ») à linkedin-image-finder, qui reprend son flow (prompt et génération sautés, enregistrement, suite) ; ne poser ici ni enregistrement ni suite ; transmettre avec chaque visuel les sources, crédits, statut des droits et restrictions, même après retouche
