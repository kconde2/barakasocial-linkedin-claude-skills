# linkedin-post-writer-sales

Workflow verrouillé de `linkedin-post-writer-sales` : 3 modes. Page générée par `scripts/build_flow_diagrams.py` depuis `skills/linkedin-post-writer-sales/scripts/flow.json` (ne pas la modifier à la main). Le script `scripts/flow.py` du skill refuse une étape tant que les précédentes ne sont pas faites ou sautées et affiche la ligne « Étape n/N ».

Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `full` · post de vente (17 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start full`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Writer Sales · full" as skill {
        state "👤 1. profil" as s_profile
        state "2. fiche de l'offre" as s_sheet
        state "👤 3. contradictions" as s_conflicts
        state "👤 4. angle et type" as s_angle
        state "👤 5. histoire humaine" as s_story
        state "📌 6. interview" as s_material
        state "7. récap" as s_recap
        state "👤 8. forme" as s_form
        state "👤 9. un post ou des versions" as s_count
        state "10. fiche" as s_brief
        state "11. versions" as s_versions
        state "12. contrôle" as s_check
        state "13. relecture" as s_review
        state "👤 14. choix" as s_choice
        state "👤 15. enregistrement" as s_save
        state "👤 16. image" as s_image
        state "👤 17. suite" as s_next
        [*] --> s_profile
        s_profile --> s_sheet
        s_sheet --> s_conflicts
        s_conflicts --> s_angle
        s_angle --> s_story
        s_story --> s_material
        s_material --> s_recap
        s_recap --> s_form
        s_form --> s_count
        s_count --> s_brief
        s_brief --> s_versions
        s_versions --> s_check
        s_check --> s_review
        s_review --> s_choice
        s_choice --> s_save
        s_save --> s_image
        s_image --> s_next
        s_story --> s_angle : boucle
        s_form --> s_story : boucle
        s_form --> s_material : boucle
        s_choice --> s_angle : boucle
        s_choice --> s_story : boucle
        s_choice --> s_material : boucle
        s_choice --> s_form : boucle
        s_choice --> s_count : boucle
        s_choice --> s_brief : boucle
        s_choice --> s_versions : boucle
        s_save --> s_choice : boucle
        s_save --> s_versions : boucle
        s_image --> s_choice : boucle
        s_image --> s_versions : boucle
        s_next --> s_choice : boucle
        s_next --> s_versions : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Post Analyzer · routed" as k_post_analyzer
    suite --> k_post_analyzer : Analyse officielle (Post Analyzer)
    k_post_analyzer --> suite : retour
    state "Comment Writer · routed" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    k_comment_writer --> suite : retour
    suite --> skill : Post suivant de la série (nouveau parcours full)
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_profile,s_conflicts,s_story,s_form,s_save optional
```

Boucles : 5. story vers 4. angle ; 8. form vers 5. story, 6. material ; 14. choice vers 4. angle, 5. story, 6. material, 8. form, 9. count, 10. brief, 11. versions ; 15. save vers 14. choice, 11. versions ; 16. image vers 14. choice, 11. versions ; 17. next vers 14. choice, 11. versions.

1. **profil** (`profile`, sautable avec une raison, 👤 auteur, sautable sans citation si la condition est remplie) : vérifier dans le profil les sections cible, preuve et offre (puis qui je suis) ; toutes présentes : sauter avec la raison « profil complet » (sans citation) ; une manque ou est partielle : le dire en une ligne avec ce que ça change, puis une carte à deux choix avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) directement (rien à lire juste avant) : la remplir maintenant ici (recommandé ; linkedin-onboarding en mode jit (flow.py start jit dans son dossier), son propre flow, cette section seulement, 3 questions au plus, écrite après accord explicite) ou continuer sans ; citer la réponse (--answer) ; une fois par conversation et par section, un refus tient ; puis reprendre ici exactement où on s'était arrêté ; sans preuve : pas de chiffres ; sans offre : espaces réservés pour l'offre, le prix et le lien
2. **fiche de l'offre** (`sheet`, obligatoire) : lire ou compléter la fiche de l'offre (promesse, transformation de → vers, pour qui et pour qui pas, mécanisme, prix et lien, problèmes, objections et croyances, déclencheurs, désirs, preuves sociales sourcées, chiffres d'usage, mots des clients, alternatives, réduction du risque, coulisses, nouveautés) ; préremplir depuis le site, les posts ou le playbook (marqué déduit, avec la source) et ne demander que le reste ; tableau court des blocs manquants et des types qu'ils bloquent ; une preuve sociale sans source ni accord reste une piste ; enregistrer les éléments sourcés utiles avec flow.py source "extrait (référence)"
3. **contradictions** (`conflicts`, sautable avec une raison, 👤 auteur, sautable sans citation si la condition est remplie) : si la fiche se contredit (deux prix, deux promesses, deux cibles) : une carte, un bloc par contradiction, avec les versions possibles, avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; attendre et citer (--answer) ; jamais trancher en silence ; aucune contradiction : sauter avec la raison (sans citation)
4. **angle et type** (`angle`, obligatoire, 👤 auteur) : un appel, deux blocs : (1) 3 angles, chacun un élément de la fiche (problème, objection, déclencheur, désir, preuve, avec son id) et la situation du lecteur qu'il ouvre, le recommandé en premier ; dans une série, jamais l'angle d'un post précédent ; (2) le type de post de vente (un des 9) qui va avec l'angle, recommandé en premier, avec une ligne sur ce que le playbook dit des types ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; attendre et citer les deux choix (--answer) ; d'autres angles : reproposer
5. **histoire humaine** (`story`, sautable avec une raison, 👤 auteur) : tableau de 2 ou 3 histoires humaines en tension que la matière soutient (personne : l'auteur ou une personne réelle avec accord ; tension ; transformation avant → après ; preuve disponible ; à confirmer), chaque ligne dit la situation de la cible que le lecteur reconnaît ; dans une série, jamais la même personne, tension ou chiffre que le post précédent (dire ce que les posts précédents ont utilisé) ; type calcul, PAS, objection ou contre-courant : l'histoire peut être la situation du lecteur, marquée comme telle ; aucune histoire en tension dans la matière : le dire et poser UNE question ciblée (un moment où l'auteur ou un client a vécu le problème) ; sorties : en choisir une, d'autres histoires, mon histoire, arrêter ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; attendre et citer (--answer) ; histoire déjà choisie par l'auteur (routé) : sauter en citant ses mots
6. **interview** (`material`, obligatoire, 📌 matière) : une fois l'histoire choisie, UN appel : un bloc par temps non couvert par le profil, la conversation ou la matière (tension, pourquoi, déclic, preuve, offre), 5 questions au plus, préremplis avec le connu (marqué déduit, avec sa source), choix multiples combinables plus texte libre, options exclusives dans un bloc à choix unique séparé, avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; ne demander que ce qui manque ; deux réponses contradictoires : UNE question de suivi qui nomme le conflit ; au plus une relance pour une réponse vague ou un chiffre manquant ; puis citer un qui, un quoi et un quand tirés des réponses de l'auteur ou d'une source enregistrée (flow.py source : fiche d'offre, preuve du profil, article, avec sa référence) ; types calcul, PAS, objection, contre-courant : le qui peut être la cible et sa situation tirées de la fiche enregistrée comme source, marquées comme situation du lecteur ; jamais de scène, de personne ni de chiffre inventés
7. **récap** (`recap`, obligatoire) : afficher le récap des faits collectés, une ligne par temps (tension, pourquoi, déclic, preuve, offre) ; un chiffre douteux, incohérent ou non sourcé : le vérifier avec l'auteur avant de l'utiliser
8. **forme** (`form`, sautable avec une raison, 👤 auteur) : proposer 2 ou 3 formes pour les 5 temps (chronologie, avant / après en blocs, chiffre qui tombe, dialogue ; lettre à mon ancien moi seulement avec une vraie histoire de l'auteur), chacune avec une ligne sur la disposition des temps, de préférence celles du playbook ; sorties : une forme, d'autres, retour aux histoires (flow.py back story), arrêter ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; attendre et citer (--answer) ; forme déjà choisie (routé) : sauter en citant
9. **un post ou des versions** (`count`, obligatoire, 👤 auteur) : si la demande de l'auteur dit déjà un post, des versions ou un nombre : done en citant ses mots ; une fiche du sujet seule ne compte pas (elle ne vient pas de l'auteur) : elle donne la recommandation mais demander quand même ; sinon demander « Un post ou des versions ? » dans un bloc à part, qui peut partir dans le même appel que la question précédente, avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; ne jamais supposer 3 ; des versions sans nombre : annoncer 3
10. **fiche** (`brief`, obligatoire) : afficher une ligne chacun : pourquoi (la scène, dite ou implicite, jamais le produit), qui parle, à qui (la cible), l'histoire humaine, l'offre avec prix et lien (ou ce qui manque), placement du lien (corps ou premier commentaire), pourquoi maintenant seulement s'il existe ; dire UNE fois par conversation qu'un lien externe peut réduire la portée et qu'un post de vente se juge en inscriptions ou demandes, pas en impressions
11. **versions** (`versions`, obligatoire) : écrire le nombre choisi à l'étape « un post ou des versions » (3 si des versions sans nombre), chacune dans une voix adaptée à la vente (confident, je dans la scène, praticien, miroir), les 5 temps dans l'ordre, jamais d'ouverture sur le produit, les titres ou le prix ; faits, mots et chiffres de l'auteur ; prix ou lien manquant : espace réservé visible ([prix]) ; puis la liste des faits à confirmer ; jamais une version déjà refusée
12. **contrôle** (`check`, obligatoire) : lancer scripts/check_post.py sur chaque texte (et lint_post si BarakaSocial est connecté) ; corriger tout défaut avant d'afficher
13. **relecture** (`review`, obligatoire) : relecture du contrat (references/reviewer.md) par un sous-agent si possible, en lui passant les lignes écrites ou validées par l'auteur dans la conversation (jamais à changer pour le style ou le ton, seulement un problème factuel), sinon soi-même avec la même liste ; afficher seulement après « disposition: show », sinon corriger et relire
14. **choix** (`choice`, obligatoire, 👤 auteur) : afficher le post ou les versions (grille Copier via ::preview dans Hermes, blocs de code ailleurs ; libellé hors du bloc : numéro, voix, ce qu'elle change), finir le tour sur ce contenu avec « Regardez, puis dites go ou donnez votre choix » ; au tour suivant, une carte avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) : en choisir une, combiner (cette ouverture avec cette offre), modifier une version, d'autres voix, retour à l'histoire ou à la forme, arrêter ; ne pas choisir veut dire qu'aucune ne va ; jamais reproposer une version refusée ; citer le choix (--answer) ; autres voix, combiner ou modifier : flow.py back versions ; retour : flow.py back story ou form
15. **enregistrement** (`save`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : seulement avec un connecteur BarakaSocial : demander en une carte : mode full avec plusieurs versions : enregistrer en brouillon sans date toutes les versions (recommandé pour les comparer plus tard), la choisie ou aucune et dire quel brouillon tient quelle version ; modes verdict et edit (un seul texte) : enregistrer ce post en brouillon sans date ou non ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; enregistrer seulement après un oui donné après cette question (cité avec --answer), un choix fait plus tôt pour une autre étape ne compte pas ; un brouillon existe déjà pour ce post : le mettre à jour au lieu d'en créer un second ; rapporter l'id du brouillon ; jamais de date, de programmation ni de publication ; refus : sauter en citant le refus ; sans connecteur : sauter avec la raison « pas de connecteur » (sans citation), donner le texte en bloc copiable et dire que rien n'est enregistré
16. **image** (`image`, obligatoire, 👤 auteur, accord frais) : Conservation du visuel courant explicitement demandée dans la réponse à l'enregistrement : done image --keep sans intervention sur les médias. Sinon : juste après l'enregistrement (ou son refus), toujours demander en une carte : trouver une image (linkedin-image-finder en mode routed (flow.py start routed dans son dossier), en lui passant la version choisie, les choix faits et l'id du brouillon de la version choisie pour associer l'image à ce brouillon sans en créer un second ; association seulement après un oui frais sur l'aperçu), pas d'image ou s'arrêter là ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; citer la réponse (--answer) ; Image Finder rend la main ici ; « s'arrêter là » : done en citant puis flow.py stop --reason ; transmettre sources, crédits, statut des droits et restrictions à Image Finder ; pour les droits inconnus il affiche l'avertissement en gras sur le visuel exact avant transfert et intègre le choix à l'envoi ; confirmation séparée après aperçu
17. **suite** (`next`, obligatoire, 👤 auteur) : proposer en une carte 2 à 4 étapes, la recommandée en premier, plus « arrêter ici », seulement celles qui ont du sens : analyse officielle (linkedin-post-analyzer en mode routé), premier commentaire (linkedin-comment-writer en mode routé ; utile si le lien va en premier commentaire), post suivant de la série (un à la fois : nouveau flow full, autre angle, autre histoire, autre preuve) ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; citer le choix (--answer) ; un skill appelé tourne en mode routé avec son propre flow et rend la main ici : ne pas valider cette étape avant son retour, puis reposer la question avec les étapes restantes ; « arrêter ici » ou un skill lancé sans retour : done en citant le choix ; une correction du texte : flow.py back vers l'étape de texte, puis nouvel enregistrement (mise à jour du brouillon) avec un oui frais ; suites déclarées dans flow.json (choices) : les écrire à la fin du message avec flow.py offer \<ids\> (la recommandée en premier, seulement celles qui ont du sens), puis valider avec flow.py done next --choice \<id ou numéro\> --answer « ses mots » ; go n'est pas un choix (il ouvre la carte) ; un retour déclaré passe par --choice, le script revient lui-même à l'étape ; aucune autre suite ; remember (Retenir une préférence) seulement quand l'auteur a dit une préférence durable ou corrigé la forme d'un texte de ce skill pendant le parcours, jamais écrite ici

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `analyze` · Analyse officielle (Post Analyzer) : passe la main à `linkedin-post-analyzer` (routed), qui rend la main ici
- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `next_post` · Post suivant de la série : nouveau parcours en mode `full`
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours

## Mode `verdict` · verdict sur un post de vente écrit (6 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start verdict`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Writer Sales · verdict" as skill {
        state "1. lecture" as s_read
        state "2. verdict 5 temps" as s_verdict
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
    state "Post Analyzer · routed" as k_post_analyzer
    suite --> k_post_analyzer : Analyse officielle (Post Analyzer)
    k_post_analyzer --> suite : retour
    state "Comment Writer · routed" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    k_comment_writer --> suite : retour
    suite --> skill : Post suivant de la série (nouveau parcours full)
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_save optional
```

Boucles : 4. save vers 3. decision ; 5. image vers 3. decision ; 6. next vers 3. decision.

1. **lecture** (`read`, obligatoire) : lire le post de vente fourni tel quel, sans le réécrire
2. **verdict 5 temps** (`verdict`, obligatoire) : tableau des 5 temps, une ligne par temps (histoire humaine en tension, pourquoi, déclic et transformation, preuve vraie, offre avec prix et lien), la ligne citée, présent, faible ou absent ; puis la correction la plus utile ; ne rien réécrire
3. **suite du verdict** (`decision`, obligatoire, 👤 auteur) : finir le tour sur le tableau avec « Regardez, puis dites go ou donnez votre choix » ; au tour suivant, une carte avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) : correction ciblée (flow.py start edit), parcours complet (flow.py start full), garder tel quel et passer à l'enregistrement, analyse officielle (linkedin-post-analyzer en mode routé, il rend la main ici), arrêter ; citer (--answer)
4. **enregistrement** (`save`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : seulement avec un connecteur BarakaSocial : demander en une carte : mode full avec plusieurs versions : enregistrer en brouillon sans date toutes les versions (recommandé pour les comparer plus tard), la choisie ou aucune et dire quel brouillon tient quelle version ; modes verdict et edit (un seul texte) : enregistrer ce post en brouillon sans date ou non ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; enregistrer seulement après un oui donné après cette question (cité avec --answer), un choix fait plus tôt pour une autre étape ne compte pas ; un brouillon existe déjà pour ce post : le mettre à jour au lieu d'en créer un second ; rapporter l'id du brouillon ; jamais de date, de programmation ni de publication ; refus : sauter en citant le refus ; sans connecteur : sauter avec la raison « pas de connecteur » (sans citation), donner le texte en bloc copiable et dire que rien n'est enregistré
5. **image** (`image`, obligatoire, 👤 auteur, accord frais) : Conservation du visuel courant explicitement demandée dans la réponse à l'enregistrement : done image --keep sans intervention sur les médias. Sinon : juste après l'enregistrement (ou son refus), toujours demander en une carte : trouver une image (linkedin-image-finder en mode routed (flow.py start routed dans son dossier), en lui passant la version choisie, les choix faits et l'id du brouillon de la version choisie pour associer l'image à ce brouillon sans en créer un second ; association seulement après un oui frais sur l'aperçu), pas d'image ou s'arrêter là ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; citer la réponse (--answer) ; Image Finder rend la main ici ; « s'arrêter là » : done en citant puis flow.py stop --reason ; transmettre sources, crédits, statut des droits et restrictions à Image Finder ; pour les droits inconnus il affiche l'avertissement en gras sur le visuel exact avant transfert et intègre le choix à l'envoi ; confirmation séparée après aperçu
6. **suite** (`next`, obligatoire, 👤 auteur) : proposer en une carte 2 à 4 étapes, la recommandée en premier, plus « arrêter ici », seulement celles qui ont du sens : analyse officielle (linkedin-post-analyzer en mode routé), premier commentaire (linkedin-comment-writer en mode routé ; utile si le lien va en premier commentaire), post suivant de la série (un à la fois : nouveau flow full, autre angle, autre histoire, autre preuve) ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; citer le choix (--answer) ; un skill appelé tourne en mode routé avec son propre flow et rend la main ici : ne pas valider cette étape avant son retour, puis reposer la question avec les étapes restantes ; « arrêter ici » ou un skill lancé sans retour : done en citant le choix ; une correction du texte : flow.py back vers l'étape de texte, puis nouvel enregistrement (mise à jour du brouillon) avec un oui frais ; suites déclarées dans flow.json (choices) : les écrire à la fin du message avec flow.py offer \<ids\> (la recommandée en premier, seulement celles qui ont du sens), puis valider avec flow.py done next --choice \<id ou numéro\> --answer « ses mots » ; go n'est pas un choix (il ouvre la carte) ; un retour déclaré passe par --choice, le script revient lui-même à l'étape ; aucune autre suite ; remember (Retenir une préférence) seulement quand l'auteur a dit une préférence durable ou corrigé la forme d'un texte de ce skill pendant le parcours, jamais écrite ici

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `analyze` · Analyse officielle (Post Analyzer) : passe la main à `linkedin-post-analyzer` (routed), qui rend la main ici
- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `next_post` · Post suivant de la série : nouveau parcours en mode `full`
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours

## Mode `edit` · correction d'un post de vente (8 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start edit`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Writer Sales · edit" as skill {
        state "1. lecture" as s_read
        state "👤 2. correction" as s_edit
        state "3. contrôle" as s_check
        state "4. relecture" as s_review
        state "👤 5. validation" as s_approve
        state "👤 6. enregistrement" as s_save
        state "👤 7. image" as s_image
        state "👤 8. suite" as s_next
        [*] --> s_read
        s_read --> s_edit
        s_edit --> s_check
        s_check --> s_review
        s_review --> s_approve
        s_approve --> s_save
        s_save --> s_image
        s_image --> s_next
        s_approve --> s_edit : boucle
        s_save --> s_approve : boucle
        s_save --> s_edit : boucle
        s_image --> s_approve : boucle
        s_image --> s_edit : boucle
        s_next --> s_edit : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Post Analyzer · routed" as k_post_analyzer
    suite --> k_post_analyzer : Analyse officielle (Post Analyzer)
    k_post_analyzer --> suite : retour
    state "Comment Writer · routed" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    k_comment_writer --> suite : retour
    suite --> skill : Post suivant de la série (nouveau parcours full)
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_save optional
```

Boucles : 5. approve vers 2. edit ; 6. save vers 5. approve, 2. edit ; 7. image vers 5. approve, 2. edit ; 8. next vers 2. edit.

1. **lecture** (`read`, obligatoire) : lire le post de vente fourni tel quel, sans le réécrire
2. **correction** (`edit`, obligatoire, 👤 auteur) : faire seulement le changement demandé ou la correction choisie (cité avec --answer) ; structure, phrases et forme de l'auteur intactes, les 5 temps gardés ; lister les changements
3. **contrôle** (`check`, obligatoire) : lancer scripts/check_post.py sur chaque texte (et lint_post si BarakaSocial est connecté) ; corriger tout défaut avant d'afficher
4. **relecture** (`review`, obligatoire) : relecture du contrat (references/reviewer.md) par un sous-agent si possible, en lui passant les lignes écrites ou validées par l'auteur dans la conversation (jamais à changer pour le style ou le ton, seulement un problème factuel), sinon soi-même avec la même liste ; afficher seulement après « disposition: show », sinon corriger et relire
5. **validation** (`approve`, obligatoire, 👤 auteur) : afficher le texte corrigé (bloc de code) avec la liste des changements, finir le tour avec « Regardez, puis dites go ou donnez votre choix » ; au tour suivant, une carte : valider, ajuster encore (flow.py back edit), arrêter ; citer (--answer)
6. **enregistrement** (`save`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : seulement avec un connecteur BarakaSocial : demander en une carte : mode full avec plusieurs versions : enregistrer en brouillon sans date toutes les versions (recommandé pour les comparer plus tard), la choisie ou aucune et dire quel brouillon tient quelle version ; modes verdict et edit (un seul texte) : enregistrer ce post en brouillon sans date ou non ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; enregistrer seulement après un oui donné après cette question (cité avec --answer), un choix fait plus tôt pour une autre étape ne compte pas ; un brouillon existe déjà pour ce post : le mettre à jour au lieu d'en créer un second ; rapporter l'id du brouillon ; jamais de date, de programmation ni de publication ; refus : sauter en citant le refus ; sans connecteur : sauter avec la raison « pas de connecteur » (sans citation), donner le texte en bloc copiable et dire que rien n'est enregistré
7. **image** (`image`, obligatoire, 👤 auteur, accord frais) : Conservation du visuel courant explicitement demandée dans la réponse à l'enregistrement : done image --keep sans intervention sur les médias. Sinon : juste après l'enregistrement (ou son refus), toujours demander en une carte : trouver une image (linkedin-image-finder en mode routed (flow.py start routed dans son dossier), en lui passant la version choisie, les choix faits et l'id du brouillon de la version choisie pour associer l'image à ce brouillon sans en créer un second ; association seulement après un oui frais sur l'aperçu), pas d'image ou s'arrêter là ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; citer la réponse (--answer) ; Image Finder rend la main ici ; « s'arrêter là » : done en citant puis flow.py stop --reason ; transmettre sources, crédits, statut des droits et restrictions à Image Finder ; pour les droits inconnus il affiche l'avertissement en gras sur le visuel exact avant transfert et intègre le choix à l'envoi ; confirmation séparée après aperçu
8. **suite** (`next`, obligatoire, 👤 auteur) : proposer en une carte 2 à 4 étapes, la recommandée en premier, plus « arrêter ici », seulement celles qui ont du sens : analyse officielle (linkedin-post-analyzer en mode routé), premier commentaire (linkedin-comment-writer en mode routé ; utile si le lien va en premier commentaire), post suivant de la série (un à la fois : nouveau flow full, autre angle, autre histoire, autre preuve) ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) ; si un contenu à lire précède, finir le tour sur le contenu avec « Regardez, puis dites go ou donnez votre choix » et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; citer le choix (--answer) ; un skill appelé tourne en mode routé avec son propre flow et rend la main ici : ne pas valider cette étape avant son retour, puis reposer la question avec les étapes restantes ; « arrêter ici » ou un skill lancé sans retour : done en citant le choix ; une correction du texte : flow.py back vers l'étape de texte, puis nouvel enregistrement (mise à jour du brouillon) avec un oui frais ; suites déclarées dans flow.json (choices) : les écrire à la fin du message avec flow.py offer \<ids\> (la recommandée en premier, seulement celles qui ont du sens), puis valider avec flow.py done next --choice \<id ou numéro\> --answer « ses mots » ; go n'est pas un choix (il ouvre la carte) ; un retour déclaré passe par --choice, le script revient lui-même à l'étape ; aucune autre suite ; remember (Retenir une préférence) seulement quand l'auteur a dit une préférence durable ou corrigé la forme d'un texte de ce skill pendant le parcours, jamais écrite ici

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `analyze` · Analyse officielle (Post Analyzer) : passe la main à `linkedin-post-analyzer` (routed), qui rend la main ici
- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `next_post` · Post suivant de la série : nouveau parcours en mode `full`
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours
