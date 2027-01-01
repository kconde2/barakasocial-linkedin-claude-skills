# linkedin-post-writer

Workflow verrouillé de `linkedin-post-writer` : 5 modes. Page générée par `scripts/build_flow_diagrams.py` depuis `skills/linkedin-post-writer/scripts/flow.json` (ne pas la modifier à la main). Le script `scripts/flow.py` du skill refuse une étape tant que les précédentes ne sont pas faites ou sautées et affiche la ligne « Étape n/N ».

Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `verdict` · verdict sur un post écrit (6 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start verdict`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Writer · verdict" as skill {
        state "1. lecture" as s_read
        state "2. verdict" as s_verdict
        state "👤 3. suite du verdict" as s_decision
        state "👤 4. enregistrement" as s_save
        state "👤 5. image" as s_image
        state "👤 6. suite" as s_next
        [*] --> s_read
        s_read --> s_verdict
        s_verdict --> s_decision
        s_decision --> s_save
        s_save --> s_image
        s_image --> s_next
        s_save --> s_decision : boucle
        s_image --> s_decision : boucle
        s_next --> s_decision : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Comment Writer · routed" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    k_comment_writer --> suite : retour
    state "Post Analyzer · routed" as k_post_analyzer
    suite --> k_post_analyzer : Analyse officielle (Post Analyzer)
    k_post_analyzer --> suite : retour
    state "Takeaway Line · routed" as k_takeaway_line
    suite --> k_takeaway_line : Phrase à emporter (Takeaway Line)
    k_takeaway_line --> suite : retour
    state "Post Compare Top · routed" as k_post_compare_top
    suite --> k_post_compare_top : Comparer à mes meilleurs posts (Post Compare Top)
    k_post_compare_top --> suite : retour
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_save optional
```

Boucles : 4. save vers 3. decision ; 5. image vers 3. decision ; 6. next vers 3. decision.

1. **lecture** (`read`, obligatoire) : lire le post fourni tel quel, sans le réécrire ; noter s'il raconte l'histoire de quelqu'un d'autre et s'il finit sur une offre
2. **verdict** (`verdict`, obligatoire) : tableau de verdict, une ligne par critère avec la ligne citée : faits vrais ou sourcés, aucune scène inventée présentée comme vécue, pourquoi (dit, implicite ou absent, jamais le produit), qui parle, interlocuteur et chute si pertinents, phrase à emporter, pas de lien ni de promo ; colonne taux du playbook seulement s'il existe ; puis un seul verdict, prêt ou à renforcer, avec la correction la plus utile ; ne rien réécrire
3. **suite du verdict** (`decision`, obligatoire, 👤 auteur) : finir le tour sur le tableau avec « Regardez, puis dites go ou donnez votre choix » ; au tour suivant, une carte avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée), un bloc par décision : (1) la suite, recommandée en premier : à renforcer, correction ciblée (flow.py start fix, puis l'étape correction) ou parcours complet (flow.py start full) ; prêt, passer à l'enregistrement, phrase à emporter si la ligne manque, analyse officielle (skills appelés en mode routé, ils rendent la main ici) ; plus « arrêter ici » ; (2) seulement si le pourquoi manque (histoire de quelqu'un d'autre, auteur absent, lien non évident) : la question du pourquoi facultative avec « aucun, garder tel quel » (une réponse qui ajoute une ligne passe par flow.py start refine) ; (3) seulement pour un post de vente : le vérifier avec les 5 temps (flow.py stop --reason « routé vers linkedin-post-writer-sales », charger ce spécialiste et lancer son mode verdict : flow.py start verdict dans son dossier) ; citer la réponse (--answer)
4. **enregistrement** (`save`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : seulement avec un connecteur BarakaSocial : demander en une carte : enregistrer en brouillon sans date la version choisie ou aucune ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; enregistrer seulement après un oui donné après cette question (cité avec --answer), un choix fait plus tôt pour une autre étape ne compte pas ; un brouillon existe déjà pour ce post : le mettre à jour au lieu d'en créer un second ; rapporter l'id du brouillon ; jamais de date, de programmation ni de publication ; refus : sauter en citant le refus ; sans connecteur : sauter avec la raison « pas de connecteur » (sans citation), donner le texte en bloc copiable et dire que rien n'est enregistré
5. **image** (`image`, obligatoire, 👤 auteur, accord frais) : Conservation du visuel courant explicitement demandée dans la réponse à l'enregistrement : done image --keep sans intervention sur les médias. Sinon : juste après l'enregistrement (ou son refus), toujours demander en une carte : trouver une image (linkedin-image-finder en mode routed (flow.py start routed dans son dossier), en lui passant le post, les choix faits et l'id du brouillon pour associer l'image à ce brouillon sans en créer un second ; association seulement après un oui frais sur l'aperçu), pas d'image ou s'arrêter là ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; citer la réponse (--answer) ; Image Finder rend la main ici ; « s'arrêter là » : done en citant puis flow.py stop --reason ; transmettre sources, crédits, statut des droits et restrictions à Image Finder ; pour les droits inconnus il affiche l'avertissement en gras sur le visuel exact avant transfert et intègre le choix à l'envoi ; confirmation séparée après aperçu
6. **suite** (`next`, obligatoire, 👤 auteur) : proposer en une carte 2 à 4 étapes, la recommandée en premier, plus « arrêter ici », seulement celles qui ont du sens : premier commentaire (linkedin-comment-writer en mode routé, avec le post et l'id du brouillon), analyse officielle si pas encore faite (linkedin-post-analyzer en mode routé), phrase à emporter si signalée et pas faite ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; citer le choix (--answer) ; un skill appelé tourne en mode routé avec son propre flow et rend la main ici : ne pas valider cette étape avant son retour, puis reposer la question avec les étapes restantes ; « arrêter ici » ou un skill lancé sans retour : done en citant le choix ; une correction du texte : flow.py back vers l'étape de texte, puis nouvel enregistrement (mise à jour du brouillon) avec un oui frais ; suites déclarées dans flow.json (choices) : les écrire à la fin du message avec flow.py offer \<ids\> (la recommandée en premier, seulement celles qui ont du sens), puis valider avec flow.py done next --choice \<id ou numéro\> --answer « ses mots » ; go n'est pas un choix (il ouvre la carte) ; un retour déclaré passe par --choice, le script revient lui-même à l'étape ; aucune autre suite ; remember (Retenir une préférence) seulement quand l'auteur a dit une préférence durable ou corrigé la forme d'un texte de ce skill pendant le parcours, jamais écrite ici

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `analyze` · Analyse officielle (Post Analyzer) : passe la main à `linkedin-post-analyzer` (routed), qui rend la main ici
- `takeaway` · Phrase à emporter (Takeaway Line) : passe la main à `linkedin-takeaway-line` (routed), qui rend la main ici
- `compare` · Comparer à mes meilleurs posts (Post Compare Top) : passe la main à `linkedin-post-compare-top` (routed), qui rend la main ici
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours

## Mode `fix` · correction ciblée (7 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start fix`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Writer · fix" as skill {
        state "👤 1. correction ciblée" as s_fix
        state "2. contrôle" as s_check
        state "3. relecture" as s_review
        state "👤 4. avant l'enregistrement" as s_finish
        state "👤 5. enregistrement" as s_save
        state "👤 6. image" as s_image
        state "👤 7. suite" as s_next
        [*] --> s_fix
        s_fix --> s_check
        s_check --> s_review
        s_review --> s_finish
        s_finish --> s_save
        s_save --> s_image
        s_image --> s_next
        s_finish --> s_fix : boucle
        s_save --> s_finish : boucle
        s_save --> s_fix : boucle
        s_image --> s_finish : boucle
        s_image --> s_fix : boucle
        s_next --> s_finish : boucle
        s_next --> s_fix : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Comment Writer · routed" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    k_comment_writer --> suite : retour
    state "Post Analyzer · routed" as k_post_analyzer
    suite --> k_post_analyzer : Analyse officielle (Post Analyzer)
    k_post_analyzer --> suite : retour
    state "Takeaway Line · routed" as k_takeaway_line
    suite --> k_takeaway_line : Phrase à emporter (Takeaway Line)
    k_takeaway_line --> suite : retour
    state "Post Compare Top · routed" as k_post_compare_top
    suite --> k_post_compare_top : Comparer à mes meilleurs posts (Post Compare Top)
    k_post_compare_top --> suite : retour
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_finish,s_save optional
```

Boucles : 4. finish vers 1. fix ; 5. save vers 4. finish, 1. fix ; 6. image vers 4. finish, 1. fix ; 7. next vers 4. finish, 1. fix.

1. **correction ciblée** (`fix`, obligatoire, 👤 auteur) : corriger seulement le point choisi par l'auteur après le verdict (cité avec --answer) ; structure, phrases et forme intactes ; rien d'autre ne bouge ; correction qui remonte l'enjeu (par exemple venue de linkedin-post-compare-top) : remonter seulement ce qui ouvre la question et garder la cause et les conséquences plus bas, selon le parcours de découverte transmis ; relire ensemble l'ouverture et le paragraphe qui suit : si le post repose sur une découverte, l'ouverture donne ce qui ouvre la question (souvent le fait surprenant seul), le paragraphe suivant commence à y répondre avec du neuf et chaque passage apporte une explication, une preuve ou une conséquence nouvelle ; ne pas concentrer dans l'ouverture le fait surprenant, sa cause et ce que fait la personne ; une ouverture peut donner le résultat d'emblée si la suite apporte une explication, une preuve ou une conséquence ; lister les changements
2. **contrôle** (`check`, obligatoire) : lancer scripts/check_post.py sur chaque texte (et lint_post si BarakaSocial est connecté) ; corriger tout défaut avant d'afficher
3. **relecture** (`review`, obligatoire) : relecture du contrat (references/reviewer.md) par un sous-agent si possible, en lui passant les lignes écrites ou validées par l'auteur dans la conversation (jamais à changer pour le style ou le ton, seulement un problème factuel), sinon soi-même avec la même liste ; afficher seulement après « disposition: show », sinon corriger et relire ; la relecture rend la grille du lecteur (émotion, compris en 1 seconde, lecture qui dure, partage, commentaire, avis contraire : ✅, ⚠️ ou ❌ par version) ; un ❌ obligatoire (émotion, 1 seconde, lecture qui dure, actions visées par la fiche) impose de corriger
4. **avant l'enregistrement** (`finish`, sautable avec une raison, 👤 auteur) : afficher le texte retenu s'il n'est pas déjà à l'écran (bloc de code) ; signaler en une ligne s'il n'a aucune phrase à emporter au milieu ou à la fin (l'ouverture ne compte pas), sans l'ajouter soi-même ; puis une carte : passer à l'enregistrement (recommandé si rien ne manque), ajuster encore (flow.py back draft en compose, sinon fix, refine ou versions selon le mode), phrase à emporter (linkedin-takeaway-line, si signalée), analyse officielle (linkedin-post-analyzer), arrêter ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; citer le choix (--answer) ; un skill choisi tourne en mode routé avec son propre flow et rend la main ici sans poser d'enregistrement ni d'image ; s'il a modifié le texte, le montrer, puis done ici ; « passer à l'enregistrement » : done en citant
5. **enregistrement** (`save`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : seulement avec un connecteur BarakaSocial : demander en une carte : enregistrer en brouillon sans date la version choisie ou aucune ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; enregistrer seulement après un oui donné après cette question (cité avec --answer), un choix fait plus tôt pour une autre étape ne compte pas ; un brouillon existe déjà pour ce post : le mettre à jour au lieu d'en créer un second ; rapporter l'id du brouillon ; jamais de date, de programmation ni de publication ; refus : sauter en citant le refus ; sans connecteur : sauter avec la raison « pas de connecteur » (sans citation), donner le texte en bloc copiable et dire que rien n'est enregistré
6. **image** (`image`, obligatoire, 👤 auteur, accord frais) : Conservation du visuel courant explicitement demandée dans la réponse à l'enregistrement : done image --keep sans intervention sur les médias. Sinon : juste après l'enregistrement (ou son refus), toujours demander en une carte : trouver une image (linkedin-image-finder en mode routed (flow.py start routed dans son dossier), en lui passant le post, les choix faits et l'id du brouillon pour associer l'image à ce brouillon sans en créer un second ; association seulement après un oui frais sur l'aperçu), pas d'image ou s'arrêter là ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; citer la réponse (--answer) ; Image Finder rend la main ici ; « s'arrêter là » : done en citant puis flow.py stop --reason ; transmettre sources, crédits, statut des droits et restrictions à Image Finder ; pour les droits inconnus il affiche l'avertissement en gras sur le visuel exact avant transfert et intègre le choix à l'envoi ; confirmation séparée après aperçu
7. **suite** (`next`, obligatoire, 👤 auteur) : proposer en une carte 2 à 4 étapes, la recommandée en premier, plus « arrêter ici », seulement celles qui ont du sens : premier commentaire (linkedin-comment-writer en mode routé, avec le post et l'id du brouillon), analyse officielle si pas encore faite (linkedin-post-analyzer en mode routé), phrase à emporter si signalée et pas faite ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; citer le choix (--answer) ; un skill appelé tourne en mode routé avec son propre flow et rend la main ici : ne pas valider cette étape avant son retour, puis reposer la question avec les étapes restantes ; « arrêter ici » ou un skill lancé sans retour : done en citant le choix ; une correction du texte : flow.py back vers l'étape de texte, puis nouvel enregistrement (mise à jour du brouillon) avec un oui frais ; suites déclarées dans flow.json (choices) : les écrire à la fin du message avec flow.py offer \<ids\> (la recommandée en premier, seulement celles qui ont du sens), puis valider avec flow.py done next --choice \<id ou numéro\> --answer « ses mots » ; go n'est pas un choix (il ouvre la carte) ; un retour déclaré passe par --choice, le script revient lui-même à l'étape ; aucune autre suite ; remember (Retenir une préférence) seulement quand l'auteur a dit une préférence durable ou corrigé la forme d'un texte de ce skill pendant le parcours, jamais écrite ici

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `analyze` · Analyse officielle (Post Analyzer) : passe la main à `linkedin-post-analyzer` (routed), qui rend la main ici
- `takeaway` · Phrase à emporter (Takeaway Line) : passe la main à `linkedin-takeaway-line` (routed), qui rend la main ici
- `compare` · Comparer à mes meilleurs posts (Post Compare Top) : passe la main à `linkedin-post-compare-top` (routed), qui rend la main ici
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours

## Mode `refine` · affinage du texte de l'auteur (9 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start refine`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Writer · refine" as skill {
        state "1. lecture" as s_read
        state "2. pourquoi" as s_why
        state "3. affinage" as s_refine
        state "4. contrôle" as s_check
        state "5. relecture" as s_review
        state "👤 6. avant l'enregistrement" as s_finish
        state "👤 7. enregistrement" as s_save
        state "👤 8. image" as s_image
        state "👤 9. suite" as s_next
        [*] --> s_read
        s_read --> s_why
        s_why --> s_refine
        s_refine --> s_check
        s_check --> s_review
        s_review --> s_finish
        s_finish --> s_save
        s_save --> s_image
        s_image --> s_next
        s_finish --> s_refine : boucle
        s_finish --> s_why : boucle
        s_save --> s_finish : boucle
        s_save --> s_refine : boucle
        s_image --> s_finish : boucle
        s_image --> s_refine : boucle
        s_next --> s_finish : boucle
        s_next --> s_refine : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Comment Writer · routed" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    k_comment_writer --> suite : retour
    state "Post Analyzer · routed" as k_post_analyzer
    suite --> k_post_analyzer : Analyse officielle (Post Analyzer)
    k_post_analyzer --> suite : retour
    state "Takeaway Line · routed" as k_takeaway_line
    suite --> k_takeaway_line : Phrase à emporter (Takeaway Line)
    k_takeaway_line --> suite : retour
    state "Post Compare Top · routed" as k_post_compare_top
    suite --> k_post_compare_top : Comparer à mes meilleurs posts (Post Compare Top)
    k_post_compare_top --> suite : retour
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_why,s_finish,s_save optional
```

Boucles : 6. finish vers 3. refine, 2. why ; 7. save vers 6. finish, 3. refine ; 8. image vers 6. finish, 3. refine ; 9. next vers 6. finish, 3. refine.

1. **lecture** (`read`, obligatoire) : lire le post fourni tel quel, sans le réécrire ; noter s'il raconte l'histoire de quelqu'un d'autre et s'il finit sur une offre
2. **pourquoi** (`why`, sautable avec une raison) : chercher le pourquoi dans la matière : une scène vue, vécue ou entendue, dite ou implicite, jamais le produit ni l'offre ; implicite accepté si le métier, le titre ou une actualité connue le rend évident ; un calcul brut ou un chiffre fort peut en tenir lieu (alors ne rien demander) ; sinon UNE question facultative « Qu'est-ce qui vous a fait penser à ça ? Vous l'avez vécu, vu ou entendu ? » avec l'option « aucun, écris sans », dans le même appel que les autres questions de collecte quand il y en a (bloc séparé), avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; jamais de scène inventée ; noter le pourquoi dans la fiche, marqué dit ou implicite
3. **affinage** (`refine`, obligatoire) : garder le texte et la forme de l'auteur ; changer seulement ce qui est demandé ; pour un pourquoi, au plus une ligne simple ; lister les changements
4. **contrôle** (`check`, obligatoire) : lancer scripts/check_post.py sur chaque texte (et lint_post si BarakaSocial est connecté) ; corriger tout défaut avant d'afficher
5. **relecture** (`review`, obligatoire) : relecture du contrat (references/reviewer.md) par un sous-agent si possible, en lui passant les lignes écrites ou validées par l'auteur dans la conversation (jamais à changer pour le style ou le ton, seulement un problème factuel), sinon soi-même avec la même liste ; afficher seulement après « disposition: show », sinon corriger et relire ; la relecture rend la grille du lecteur (émotion, compris en 1 seconde, lecture qui dure, partage, commentaire, avis contraire : ✅, ⚠️ ou ❌ par version) ; un ❌ obligatoire (émotion, 1 seconde, lecture qui dure, actions visées par la fiche) impose de corriger
6. **avant l'enregistrement** (`finish`, sautable avec une raison, 👤 auteur) : afficher le texte retenu s'il n'est pas déjà à l'écran (bloc de code) ; signaler en une ligne s'il n'a aucune phrase à emporter au milieu ou à la fin (l'ouverture ne compte pas), sans l'ajouter soi-même ; puis une carte : passer à l'enregistrement (recommandé si rien ne manque), ajuster encore (flow.py back draft en compose, sinon fix, refine ou versions selon le mode), phrase à emporter (linkedin-takeaway-line, si signalée), analyse officielle (linkedin-post-analyzer), arrêter ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; citer le choix (--answer) ; un skill choisi tourne en mode routé avec son propre flow et rend la main ici sans poser d'enregistrement ni d'image ; s'il a modifié le texte, le montrer, puis done ici ; « passer à l'enregistrement » : done en citant
7. **enregistrement** (`save`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : seulement avec un connecteur BarakaSocial : demander en une carte : enregistrer en brouillon sans date la version choisie ou aucune ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; enregistrer seulement après un oui donné après cette question (cité avec --answer), un choix fait plus tôt pour une autre étape ne compte pas ; un brouillon existe déjà pour ce post : le mettre à jour au lieu d'en créer un second ; rapporter l'id du brouillon ; jamais de date, de programmation ni de publication ; refus : sauter en citant le refus ; sans connecteur : sauter avec la raison « pas de connecteur » (sans citation), donner le texte en bloc copiable et dire que rien n'est enregistré
8. **image** (`image`, obligatoire, 👤 auteur, accord frais) : Conservation du visuel courant explicitement demandée dans la réponse à l'enregistrement : done image --keep sans intervention sur les médias. Sinon : juste après l'enregistrement (ou son refus), toujours demander en une carte : trouver une image (linkedin-image-finder en mode routed (flow.py start routed dans son dossier), en lui passant le post, les choix faits et l'id du brouillon pour associer l'image à ce brouillon sans en créer un second ; association seulement après un oui frais sur l'aperçu), pas d'image ou s'arrêter là ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; citer la réponse (--answer) ; Image Finder rend la main ici ; « s'arrêter là » : done en citant puis flow.py stop --reason ; transmettre sources, crédits, statut des droits et restrictions à Image Finder ; pour les droits inconnus il affiche l'avertissement en gras sur le visuel exact avant transfert et intègre le choix à l'envoi ; confirmation séparée après aperçu
9. **suite** (`next`, obligatoire, 👤 auteur) : proposer en une carte 2 à 4 étapes, la recommandée en premier, plus « arrêter ici », seulement celles qui ont du sens : premier commentaire (linkedin-comment-writer en mode routé, avec le post et l'id du brouillon), analyse officielle si pas encore faite (linkedin-post-analyzer en mode routé), phrase à emporter si signalée et pas faite ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; citer le choix (--answer) ; un skill appelé tourne en mode routé avec son propre flow et rend la main ici : ne pas valider cette étape avant son retour, puis reposer la question avec les étapes restantes ; « arrêter ici » ou un skill lancé sans retour : done en citant le choix ; une correction du texte : flow.py back vers l'étape de texte, puis nouvel enregistrement (mise à jour du brouillon) avec un oui frais ; suites déclarées dans flow.json (choices) : les écrire à la fin du message avec flow.py offer \<ids\> (la recommandée en premier, seulement celles qui ont du sens), puis valider avec flow.py done next --choice \<id ou numéro\> --answer « ses mots » ; go n'est pas un choix (il ouvre la carte) ; un retour déclaré passe par --choice, le script revient lui-même à l'étape ; aucune autre suite ; remember (Retenir une préférence) seulement quand l'auteur a dit une préférence durable ou corrigé la forme d'un texte de ce skill pendant le parcours, jamais écrite ici

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `analyze` · Analyse officielle (Post Analyzer) : passe la main à `linkedin-post-analyzer` (routed), qui rend la main ici
- `takeaway` · Phrase à emporter (Takeaway Line) : passe la main à `linkedin-takeaway-line` (routed), qui rend la main ici
- `compare` · Comparer à mes meilleurs posts (Post Compare Top) : passe la main à `linkedin-post-compare-top` (routed), qui rend la main ici
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours

## Mode `full` · parcours complet (17 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start full`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Writer · full" as skill {
        state "1. type de post" as s_type
        state "2. pourquoi" as s_why
        state "👤 3. sources externes" as s_sources
        state "📌 4. matière" as s_material
        state "👤 5. angle" as s_angle
        state "👤 6. histoire" as s_story
        state "👤 7. forme" as s_form
        state "👤 8. un post ou des versions" as s_count
        state "9. fiche" as s_brief
        state "10. écriture" as s_versions
        state "11. contrôle" as s_check
        state "12. relecture" as s_review
        state "👤 13. choix" as s_choice
        state "👤 14. avant l'enregistrement" as s_finish
        state "👤 15. enregistrement" as s_save
        state "👤 16. image" as s_image
        state "👤 17. suite" as s_next
        [*] --> s_type
        s_type --> s_why
        s_why --> s_sources
        s_sources --> s_material
        s_material --> s_angle
        s_angle --> s_story
        s_story --> s_form
        s_form --> s_count
        s_count --> s_brief
        s_brief --> s_versions
        s_versions --> s_check
        s_check --> s_review
        s_review --> s_choice
        s_choice --> s_finish
        s_finish --> s_save
        s_save --> s_image
        s_image --> s_next
        s_material --> s_sources : boucle
        s_story --> s_angle : boucle
        s_form --> s_story : boucle
        s_form --> s_angle : boucle
        s_count --> s_form : boucle
        s_count --> s_story : boucle
        s_count --> s_angle : boucle
        s_choice --> s_versions : boucle
        s_choice --> s_brief : boucle
        s_choice --> s_count : boucle
        s_choice --> s_form : boucle
        s_choice --> s_story : boucle
        s_choice --> s_angle : boucle
        s_choice --> s_material : boucle
        s_choice --> s_sources : boucle
        s_finish --> s_choice : boucle
        s_finish --> s_versions : boucle
        s_save --> s_finish : boucle
        s_save --> s_choice : boucle
        s_save --> s_versions : boucle
        s_image --> s_finish : boucle
        s_image --> s_choice : boucle
        s_image --> s_versions : boucle
        s_next --> s_finish : boucle
        s_next --> s_choice : boucle
        s_next --> s_versions : boucle
        s_next --> s_form : boucle
        s_next --> s_story : boucle
        s_next --> s_angle : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Comment Writer · routed" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    k_comment_writer --> suite : retour
    state "Post Analyzer · routed" as k_post_analyzer
    suite --> k_post_analyzer : Analyse officielle (Post Analyzer)
    k_post_analyzer --> suite : retour
    state "Takeaway Line · routed" as k_takeaway_line
    suite --> k_takeaway_line : Phrase à emporter (Takeaway Line)
    k_takeaway_line --> suite : retour
    state "Post Compare Top · routed" as k_post_compare_top
    suite --> k_post_compare_top : Comparer à mes meilleurs posts (Post Compare Top)
    k_post_compare_top --> suite : retour
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_why,s_sources,s_angle,s_story,s_form,s_finish,s_save optional
```

Boucles : 4. material vers 3. sources ; 6. story vers 5. angle ; 7. form vers 6. story, 5. angle ; 8. count vers 7. form, 6. story, 5. angle ; 13. choice vers 10. versions, 9. brief, 8. count, 7. form, 6. story, 5. angle, 4. material, 3. sources ; 14. finish vers 13. choice, 10. versions ; 15. save vers 14. finish, 13. choice, 10. versions ; 16. image vers 14. finish, 13. choice, 10. versions ; 17. next vers 14. finish, 13. choice, 10. versions, 7. form, 6. story, 5. angle.

1. **type de post** (`type`, obligatoire) : décider le type depuis la demande, la fiche et le profil et le dire en une ligne ; vente ou opportunité : flow.py stop --reason "routé vers linkedin-post-writer-sales", charger ce spécialiste (../linkedin-post-writer-sales/SKILL.md d'abord) qui démarre son propre flow, en lui passant la matière, la fiche, l'offre, l'objectif et chaque choix déjà fait ; image fournie : même chose vers linkedin-post-writer-from-image (en gardant les 5 temps si c'est aussi un post de vente) ; spécialiste absent : le dire, proposer de l'installer ou d'écrire ici avec les 5 temps en tête ; type flou : un bloc de question avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) directement (rien à lire juste avant), le type recommandé en premier et attendre ; autre post : continuer ici
2. **pourquoi** (`why`, sautable avec une raison) : chercher le pourquoi dans la matière : une scène vue, vécue ou entendue, dite ou implicite, jamais le produit ni l'offre ; implicite accepté si le métier, le titre ou une actualité connue le rend évident ; un calcul brut ou un chiffre fort peut en tenir lieu (alors ne rien demander) ; sinon UNE question facultative « Qu'est-ce qui vous a fait penser à ça ? Vous l'avez vécu, vu ou entendu ? » avec l'option « aucun, écris sans », dans le même appel que les autres questions de collecte quand il y en a (bloc séparé), avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; jamais de scène inventée ; noter le pourquoi dans la fiche, marqué dit ou implicite
3. **sources externes** (`sources`, sautable avec une raison, 👤 auteur, sautable sans citation si la condition est remplie) : si la scène n'est pas confirmée par l'auteur, si le sujet est mince ou s'il manque un chiffre ou un enjeu concret : chercher des faits réels et sourcés (incidents publics, études, rapports officiels, récit d'origine, posts publiés de l'auteur) et les montrer en tableau court (fait ou chiffre, source et date, usage possible), marqués externes ; finir le tour sur le tableau, puis l'auteur choisit (cité avec --answer), avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; enregistrer chaque fait retenu avec flow.py source "extrait (référence)" ; jamais un fait externe présenté comme vécu par l'auteur, jamais un chiffre inventé ; matière déjà suffisante ou pas d'accès web : sauter avec la raison (sans citation)
4. **matière** (`material`, obligatoire, 📌 matière) : citer un qui (personne ou entreprise nommée ; pour une opinion, l'auteur lui-même ou la phrase, la croyance ou le chiffre en face), un quoi (ce qu'elle a fait ou dit) et un quand, tirés des messages de l'auteur OU d'une source documentée enregistrée avec flow.py source (article, plainte, rapport, avec sa référence) ; opinion, calcul brut ou explication neutre : ne pas exiger de scène vécue ni d'émotion, les mots de l'auteur ou la source suffisent ; s'il en manque un, poser UNE question avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) et attendre ou dire que la matière est trop mince et proposer : ajouter de la vraie matière, une forme courte, abandonner (flow.py stop --reason) ; jamais de matière inventée
5. **angle** (`angle`, sautable avec une raison, 👤 auteur) : nouveau post sans angle choisi : trouver l'angle avant l'histoire avec linkedin-angle-finder en mode routed (../linkedin-angle-finder/SKILL.md d'abord, flow.py start routed dans son dossier), en lui passant la matière avec sa provenance et les choix déjà faits ; il propose 5 à 6 angles vraiment différents (chacun ouvre une autre discussion même si la fin est identique ; raconter le même point autrement n'est pas un angle), l'auteur choisit et il rend la fiche de l'angle ici ; enregistrer aussi ici le message de l'auteur (flow.py author) et valider en citant son choix (--answer) ; skill absent : le dire, proposer de l'installer ou proposer ici 5 à 6 angles distincts avec les mêmes critères (de quoi parle vraiment le post, émotion visée tirée d'un fait, question éditoriale claire sans réponse à retarder, action du lecteur, risque ou fait manquant ; prise de position sans position réelle de l'auteur marquée « à valider »), en tableau, la recommandée en premier ; finir le tour sur le tableau avec « Regardez, puis dites go ou donnez votre choix » puis, au tour suivant (sauf si l'auteur a déjà répondu), une carte avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; angle déjà choisi par l'auteur (dans sa demande ou une fiche de sujet qu'il a choisie) ou histoire déjà choisie : sauter en citant ses mots
6. **histoire** (`story`, sautable avec une raison, 👤 auteur) : énoncer en une phrase l'histoire qui porte l'angle choisi (qui fait quoi et ce qui suit, sans retournement obligatoire) ; proposer 1 à 3 histoires que la matière soutient pour cet angle, la recommandée en premier, jamais le même point raconté autrement (c'est la forme et la voix) ; sorties : en choisir une, d'autres histoires, retour à l'angle (flow.py back angle), mon idée, arrêter ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; attendre le choix (cité avec --answer) ; « choisis pour moi » seulement si l'auteur le dit (citer cette demande) ; histoire déjà choisie par l'auteur : sauter en citant ses mots
7. **forme** (`form`, sautable avec une raison, 👤 auteur) : montrer 3 à 5 formes du catalogue (references/forms.md) qui portent l'histoire choisie et dire en une ligne celle que vous prendriez et pourquoi ; préférer les formes confirmées par le playbook d'écriture et citer ses alertes ; environ un post sur cinq, proposer une forme marquée « à tester » ; sorties : une forme, d'autres formes, retour à l'histoire (flow.py back story), arrêter ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; attendre le choix (cité avec --answer) ; un texte déjà écrit par l'auteur fixe sa forme (sauter en citant)
8. **un post ou des versions** (`count`, obligatoire, 👤 auteur) : si la demande de l'auteur dit déjà un post, des versions ou un nombre : done en citant ses mots ; une fiche du sujet seule ne compte pas (elle ne vient pas de l'auteur) : elle donne la recommandation mais demander quand même ; sinon demander « Un post ou des versions ? » dans un bloc à part, qui peut partir dans le même appel que la forme, avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; ne jamais supposer 3 ; des versions sans nombre : annoncer 3
9. **fiche** (`brief`, obligatoire) : afficher, une ligne chacun : angle choisi (de quoi parle vraiment le post) et ce que la situation révèle sans imposer de chute, pourquoi (dit ou implicite), qui parle (posture fondée sur des faits vrais), à qui, objectif et levier, pourquoi maintenant seulement s'il existe (fait daté, sourcé ou fourni, jamais demandé)
10. **écriture** (`versions`, obligatoire) : écrire le nombre choisi (un post ou N versions chacune dans une voix différente de references/voices.md, de préférence celles du playbook) dans l'histoire et la forme choisies ; écrire l'ouverture soi-même à partir de la matière (scène, contraste, conséquence, opinion ou question déjà soutenus), une ouverture distincte par version, corps et fin adaptés ; garder une ouverture déjà choisie par l'auteur et signaler un fait manquant qu'elle promet au lieu de l'inventer ; jamais une version déjà refusée ; écrire contre la grille du lecteur de la fiche : émotion portée par une personne, un chiffre précis ou une phrase dite (un groupe nommé en général reste abstrait), enchaînement naturel des faits sans retarder la réponse ni ajouter de dialogue artificiel, action du lecteur visée construite dans le contenu (quelqu'un à qui l'envoyer, un vrai arbitrage à commenter, une position contestable) ; relire ensemble l'ouverture et le paragraphe qui suit : si le post repose sur une découverte, l'ouverture donne ce qui ouvre la question (souvent le fait surprenant seul), le paragraphe suivant commence à y répondre avec du neuf et chaque passage apporte une explication, une preuve ou une conséquence nouvelle ; ne pas concentrer dans l'ouverture le fait surprenant, sa cause et ce que fait la personne ; une ouverture peut donner le résultat d'emblée si la suite apporte une explication, une preuve ou une conséquence
11. **contrôle** (`check`, obligatoire) : lancer scripts/check_post.py sur chaque texte (et lint_post si BarakaSocial est connecté) ; corriger tout défaut avant d'afficher
12. **relecture** (`review`, obligatoire) : relecture du contrat (references/reviewer.md) par un sous-agent si possible, en lui passant les lignes écrites ou validées par l'auteur dans la conversation (jamais à changer pour le style ou le ton, seulement un problème factuel), sinon soi-même avec la même liste ; afficher seulement après « disposition: show », sinon corriger et relire ; la relecture rend la grille du lecteur (émotion, compris en 1 seconde, lecture qui dure, partage, commentaire, avis contraire : ✅, ⚠️ ou ❌ par version) ; un ❌ obligatoire (émotion, 1 seconde, lecture qui dure, actions visées par la fiche) impose de corriger
13. **choix** (`choice`, obligatoire, 👤 auteur) : afficher le post ou les versions (grille Copier via ::preview dans Hermes, blocs de code ailleurs ; libellé hors du bloc : numéro, voix, ce qu'elle change ; sous les versions, la grille du lecteur rendue par la relecture, une ligne par version), finir le tour sur ce contenu avec « Regardez, puis dites go ou donnez votre choix » ; au tour suivant, une carte avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) : en choisir une (ou valider le post unique), combiner, modifier une version, d'autres versions dans d'autres voix, retour à l'histoire ou à la forme, arrêter ; ne pas choisir veut dire qu'aucune ne va ; jamais reproposer une version refusée ; citer le choix (--answer) ; d'autres voix, combiner ou modifier : flow.py back versions ; retour : flow.py back story ou form
14. **avant l'enregistrement** (`finish`, sautable avec une raison, 👤 auteur) : afficher le texte retenu s'il n'est pas déjà à l'écran (bloc de code) ; signaler en une ligne s'il n'a aucune phrase à emporter au milieu ou à la fin (l'ouverture ne compte pas), sans l'ajouter soi-même ; puis une carte : passer à l'enregistrement (recommandé si rien ne manque), ajuster encore (flow.py back draft en compose, sinon fix, refine ou versions selon le mode), phrase à emporter (linkedin-takeaway-line, si signalée), analyse officielle (linkedin-post-analyzer), arrêter ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; citer le choix (--answer) ; un skill choisi tourne en mode routé avec son propre flow et rend la main ici sans poser d'enregistrement ni d'image ; s'il a modifié le texte, le montrer, puis done ici ; « passer à l'enregistrement » : done en citant
15. **enregistrement** (`save`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : seulement avec un connecteur BarakaSocial : demander en une carte : enregistrer en brouillon sans date la version choisie ou aucune ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; enregistrer seulement après un oui donné après cette question (cité avec --answer), un choix fait plus tôt pour une autre étape ne compte pas ; un brouillon existe déjà pour ce post : le mettre à jour au lieu d'en créer un second ; rapporter l'id du brouillon ; jamais de date, de programmation ni de publication ; refus : sauter en citant le refus ; sans connecteur : sauter avec la raison « pas de connecteur » (sans citation), donner le texte en bloc copiable et dire que rien n'est enregistré
16. **image** (`image`, obligatoire, 👤 auteur, accord frais) : Conservation du visuel courant explicitement demandée dans la réponse à l'enregistrement : done image --keep sans intervention sur les médias. Sinon : juste après l'enregistrement (ou son refus), toujours demander en une carte : trouver une image (linkedin-image-finder en mode routed (flow.py start routed dans son dossier), en lui passant le post, les choix faits et l'id du brouillon pour associer l'image à ce brouillon sans en créer un second ; association seulement après un oui frais sur l'aperçu), pas d'image ou s'arrêter là ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; citer la réponse (--answer) ; Image Finder rend la main ici ; « s'arrêter là » : done en citant puis flow.py stop --reason ; transmettre sources, crédits, statut des droits et restrictions à Image Finder ; pour les droits inconnus il affiche l'avertissement en gras sur le visuel exact avant transfert et intègre le choix à l'envoi ; confirmation séparée après aperçu
17. **suite** (`next`, obligatoire, 👤 auteur) : proposer en une carte 2 à 4 étapes, la recommandée en premier, plus « arrêter ici », seulement celles qui ont du sens : premier commentaire (linkedin-comment-writer en mode routé, avec le post et l'id du brouillon), analyse officielle si pas encore faite (linkedin-post-analyzer en mode routé), phrase à emporter si signalée et pas faite ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; citer le choix (--answer) ; un skill appelé tourne en mode routé avec son propre flow et rend la main ici : ne pas valider cette étape avant son retour, puis reposer la question avec les étapes restantes ; « arrêter ici » ou un skill lancé sans retour : done en citant le choix ; une correction du texte : flow.py back vers l'étape de texte, puis nouvel enregistrement (mise à jour du brouillon) avec un oui frais ; suites déclarées dans flow.json (choices) : les écrire à la fin du message avec flow.py offer \<ids\> (la recommandée en premier, seulement celles qui ont du sens), puis valider avec flow.py done next --choice \<id ou numéro\> --answer « ses mots » ; go n'est pas un choix (il ouvre la carte) ; un retour déclaré passe par --choice, le script revient lui-même à l'étape ; aucune autre suite ; remember (Retenir une préférence) seulement quand l'auteur a dit une préférence durable ou corrigé la forme d'un texte de ce skill pendant le parcours, jamais écrite ici

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `analyze` · Analyse officielle (Post Analyzer) : passe la main à `linkedin-post-analyzer` (routed), qui rend la main ici
- `takeaway` · Phrase à emporter (Takeaway Line) : passe la main à `linkedin-takeaway-line` (routed), qui rend la main ici
- `compare` · Comparer à mes meilleurs posts (Post Compare Top) : passe la main à `linkedin-post-compare-top` (routed), qui rend la main ici
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours

## Mode `compose` · rédaction directe (7 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start compose`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Writer · compose" as skill {
        state "1. sujet et intention" as s_discover
        state "2. rédaction" as s_draft
        state "3. contrôle" as s_check
        state "👤 4. avant l'enregistrement" as s_finish
        state "👤 5. enregistrement" as s_save
        state "👤 6. image" as s_image
        state "👤 7. suite" as s_next
        [*] --> s_discover
        s_discover --> s_draft
        s_draft --> s_check
        s_check --> s_finish
        s_finish --> s_save
        s_save --> s_image
        s_image --> s_next
        s_finish --> s_draft : boucle
        s_finish --> s_discover : boucle
        s_save --> s_finish : boucle
        s_save --> s_draft : boucle
        s_save --> s_discover : boucle
        s_image --> s_finish : boucle
        s_image --> s_draft : boucle
        s_image --> s_discover : boucle
        s_next --> s_finish : boucle
        s_next --> s_draft : boucle
        s_next --> s_discover : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Comment Writer · routed" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    k_comment_writer --> suite : retour
    state "Post Analyzer · routed" as k_post_analyzer
    suite --> k_post_analyzer : Analyse officielle (Post Analyzer)
    k_post_analyzer --> suite : retour
    state "Takeaway Line · routed" as k_takeaway_line
    suite --> k_takeaway_line : Phrase à emporter (Takeaway Line)
    k_takeaway_line --> suite : retour
    state "Post Compare Top · routed" as k_post_compare_top
    suite --> k_post_compare_top : Comparer à mes meilleurs posts (Post Compare Top)
    k_post_compare_top --> suite : retour
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_finish,s_save optional
```

Boucles : 4. finish vers 2. draft, 1. discover ; 5. save vers 4. finish, 2. draft, 1. discover ; 6. image vers 4. finish, 2. draft, 1. discover ; 7. next vers 4. finish, 2. draft, 1. discover.

1. **sujet et intention** (`discover`, obligatoire) : suivre references/discovery.md ; réutiliser les décisions. Si nécessaire explorer ou poser une question et attendre. Avancer seulement pour une rédaction demandée avec sujet et intention clairs. Résumer dans --note sans données sensibles
2. **rédaction** (`draft`, obligatoire) : suivre le rédacteur commun de references/discovery.md avec le profil et les exemples disponibles. Un texte par défaut. Ne pas demander de forme ni de nombre
3. **contrôle** (`check`, obligatoire) : lancer scripts/check_post.py sur chaque texte (et lint_post si BarakaSocial est connecté) ; corriger tout défaut avant d'afficher
4. **avant l'enregistrement** (`finish`, sautable avec une raison, 👤 auteur) : afficher le texte retenu s'il n'est pas déjà à l'écran (bloc de code) ; signaler en une ligne s'il n'a aucune phrase à emporter au milieu ou à la fin (l'ouverture ne compte pas), sans l'ajouter soi-même ; puis une carte : passer à l'enregistrement (recommandé si rien ne manque), ajuster encore (flow.py back draft en compose, sinon fix, refine ou versions selon le mode), phrase à emporter (linkedin-takeaway-line, si signalée), analyse officielle (linkedin-post-analyzer), arrêter ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; citer le choix (--answer) ; un skill choisi tourne en mode routé avec son propre flow et rend la main ici sans poser d'enregistrement ni d'image ; s'il a modifié le texte, le montrer, puis done ici ; « passer à l'enregistrement » : done en citant
5. **enregistrement** (`save`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : seulement avec un connecteur BarakaSocial : demander en une carte : enregistrer en brouillon sans date la version choisie ou aucune ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; enregistrer seulement après un oui donné après cette question (cité avec --answer), un choix fait plus tôt pour une autre étape ne compte pas ; un brouillon existe déjà pour ce post : le mettre à jour au lieu d'en créer un second ; rapporter l'id du brouillon ; jamais de date, de programmation ni de publication ; refus : sauter en citant le refus ; sans connecteur : sauter avec la raison « pas de connecteur » (sans citation), donner le texte en bloc copiable et dire que rien n'est enregistré
6. **image** (`image`, obligatoire, 👤 auteur, accord frais) : Conservation du visuel courant explicitement demandée dans la réponse à l'enregistrement : done image --keep sans intervention sur les médias. Sinon : juste après l'enregistrement (ou son refus), toujours demander en une carte : trouver une image (linkedin-image-finder en mode routed (flow.py start routed dans son dossier), en lui passant le post, les choix faits et l'id du brouillon pour associer l'image à ce brouillon sans en créer un second ; association seulement après un oui frais sur l'aperçu), pas d'image ou s'arrêter là ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; citer la réponse (--answer) ; Image Finder rend la main ici ; « s'arrêter là » : done en citant puis flow.py stop --reason ; transmettre sources, crédits, statut des droits et restrictions à Image Finder ; pour les droits inconnus il affiche l'avertissement en gras sur le visuel exact avant transfert et intègre le choix à l'envoi ; confirmation séparée après aperçu
7. **suite** (`next`, obligatoire, 👤 auteur) : proposer en une carte 2 à 4 étapes, la recommandée en premier, plus « arrêter ici », seulement celles qui ont du sens : premier commentaire (linkedin-comment-writer en mode routé, avec le post et l'id du brouillon), analyse officielle si pas encore faite (linkedin-post-analyzer en mode routé), phrase à emporter si signalée et pas faite ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; citer le choix (--answer) ; un skill appelé tourne en mode routé avec son propre flow et rend la main ici : ne pas valider cette étape avant son retour, puis reposer la question avec les étapes restantes ; « arrêter ici » ou un skill lancé sans retour : done en citant le choix ; une correction du texte : flow.py back vers l'étape de texte, puis nouvel enregistrement (mise à jour du brouillon) avec un oui frais ; suites déclarées dans flow.json (choices) : les écrire à la fin du message avec flow.py offer \<ids\> (la recommandée en premier, seulement celles qui ont du sens), puis valider avec flow.py done next --choice \<id ou numéro\> --answer « ses mots » ; go n'est pas un choix (il ouvre la carte) ; un retour déclaré passe par --choice, le script revient lui-même à l'étape ; aucune autre suite ; remember (Retenir une préférence) seulement quand l'auteur a dit une préférence durable ou corrigé la forme d'un texte de ce skill pendant le parcours, jamais écrite ici

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `analyze` · Analyse officielle (Post Analyzer) : passe la main à `linkedin-post-analyzer` (routed), qui rend la main ici
- `takeaway` · Phrase à emporter (Takeaway Line) : passe la main à `linkedin-takeaway-line` (routed), qui rend la main ici
- `compare` · Comparer à mes meilleurs posts (Post Compare Top) : passe la main à `linkedin-post-compare-top` (routed), qui rend la main ici
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours
