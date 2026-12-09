# linkedin-profile-optimizer

Workflow verrouillé de `linkedin-profile-optimizer` : 3 modes. Page générée par `scripts/build_flow_diagrams.py` depuis `skills/linkedin-profile-optimizer/scripts/flow.json` (ne pas la modifier à la main). Le script `scripts/flow.py` du skill refuse une étape tant que les précédentes ne sont pas faites ou sautées et affiche la ligne « Étape n/N ».

Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `rewrite` · titre, À propos (et bannière) (16 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start rewrite`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Profile Optimizer · rewrite" as skill {
        state "👤 1. éléments" as s_scope
        state "👤 2. objectif" as s_goal
        state "3. matière" as s_material
        state "4. diagnostic" as s_diagnosis
        state "👤 5. positionnement" as s_positioning
        state "6. propositions" as s_rewrite
        state "7. contrôle" as s_check
        state "8. relecture" as s_review
        state "👤 9. validation des textes" as s_validate
        state "10. texte de bannière" as s_banner_copy
        state "11. contrôle du texte de bannière" as s_banner_check
        state "12. relecture du texte de bannière" as s_banner_review
        state "13. bannière" as s_banner
        state "👤 14. validation de la bannière" as s_banner_ok
        state "15. livraison" as s_handoff
        state "👤 16. suite" as s_next
        [*] --> s_scope
        s_scope --> s_goal
        s_goal --> s_material
        s_material --> s_diagnosis
        s_diagnosis --> s_positioning
        s_positioning --> s_rewrite
        s_rewrite --> s_check
        s_check --> s_review
        s_review --> s_validate
        s_validate --> s_banner_copy
        s_banner_copy --> s_banner_check
        s_banner_check --> s_banner_review
        s_banner_review --> s_banner
        s_banner --> s_banner_ok
        s_banner_ok --> s_handoff
        s_handoff --> s_next
        s_validate --> s_rewrite : boucle
        s_validate --> s_positioning : boucle
        s_validate --> s_goal : boucle
        s_banner_ok --> s_banner : boucle
        s_banner_ok --> s_banner_copy : boucle
        s_next --> s_scope : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Topic Finder" as k_topic_finder
    suite --> k_topic_finder : Trouver un sujet pour ce positionnement (Topic Finder)
    state "Post Writer" as k_post_writer
    suite --> k_post_writer : Écrire un post (Post Writer)
    suite --> skill : Un autre élément du profil (retour à 1. éléments)
    suite --> skill : Réécrire un élément du profil (nouveau parcours rewrite)
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_goal,s_positioning,s_banner_copy,s_banner_check,s_banner_review,s_banner,s_banner_ok optional
```

Boucles : 9. validate vers 6. rewrite, 5. positioning, 2. goal ; 14. banner_ok vers 13. banner, 10. banner_copy ; 16. next vers 1. scope.

1. **éléments** (`scope`, obligatoire, 👤 auteur) : la demande dit déjà les éléments (titre, À propos, bannière ou combinaison) : faire done en la citant, sans redemander ; sinon demander quels éléments améliorer avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), plusieurs choix, carte directe si rien n'est à lire avant ; finir le tour et attendre (cité avec --answer) ; ordre conseillé titre, puis À propos, puis bannière, sauf ordre demandé ; expérience et autres sections = preuves, pas des cibles ; retouche du portrait hors périmètre
2. **objectif** (`goal`, sautable avec une raison, 👤 auteur, sautable sans citation si la condition est remplie) : objectif déjà dit : done en le citant ; s'il manque et compte pour la revue, demander « Qu'aimeriez-vous d'abord que votre profil LinkedIn vous aide à obtenir ? » (clients ou missions, emploi salarié, réputation, attirer des candidats, partenaires ou opportunités, clarifier sans but commercial, texte libre), puis seulement les précisions utiles du chemin ; une décision à la fois ou 3 questions courtes liées au plus ; s'arrêter dès qu'on en sait assez ; plusieurs objectifs : demander la priorité seulement si un arbitrage l'exige ; visibilité ou abonnés : clarifier ce qu'elle doit apporter ; options selon la limite réelle de l'outil ; outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), carte directe si rien n'est à lire avant ; finir le tour et attendre (cité avec --answer) ; ne jamais le déduire du métier ; objectif sans effet sur la demande (ex. bannière déjà briefée) : sauter sans citation avec la raison
3. **matière** (`material`, obligatoire) : partir des sections collées ou des captures ou de get_linkedin_profile sur demande (base BarakaSocial, pas LinkedIn en direct ; dire lastRetrievedAt ou date inconnue) ; get_config_profile seulement si demandé ou déjà autorisé ; un lien seul n'est pas une lecture ; ce qui n'est pas vu est « non évalué » ; versions collée et stockée différentes : suivre la version choisie, sinon demander laquelle avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) et attendre ; bannière à modifier : obtenir l'image réelle (pas l'avatar), sinon la demander ou proposer une nouvelle bannière
4. **diagnostic** (`diagnosis`, obligatoire) : dire ce que le profil communique face à l'objectif (interprétation étiquetée), évaluer clarté, précision, preuves, cohérence entre sections, prochaine action, avec extraits exacts ou détails visuels vus ; garder ce qui marche ; sans score arbitraire ; mode analyse : constats seulement, sans réécriture ni image ; repérer tout décalage de positionnement important (public, offre, rôle)
5. **positionnement** (`positioning`, sautable avec une raison, 👤 auteur, sautable sans citation si la condition est remplie) : décalage de positionnement important repéré au diagnostic : le résoudre avant de réécrire ; diagnostic affiché dans le message final du tour, fini sur « Regardez, puis dites go ou donnez votre choix » ; au tour suivant, demander le positionnement à retenir avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), 3 questions courtes au plus ; attendre et citer avec --answer ; aucun décalage : sauter sans citation avec la raison
6. **propositions** (`rewrite`, obligatoire) : pour chaque texte choisi : original, proposition ou garder, raison courte ; titre 220 et À propos 2600 caractères au plus (compter si un compteur fiable existe) ; registre et langue de la personne ; jamais de client, chiffre, résultat, témoignage ou diplôme inventé ; demander la preuve manquante ou resserrer ; éléments déjà approuvés inchangés ; après une boucle, ne changer que ce que l'auteur nomme
7. **contrôle** (`check`, obligatoire) : lancer scripts/check_post.py sur chaque texte proposé (titre, À propos) et corriger tout défaut avant d'afficher
8. **relecture** (`review`, obligatoire) : relecture du contrat (references/reviewer.md) par un sous-agent si possible, en lui passant les lignes écrites ou validées par l'auteur dans la conversation (jamais à changer pour le style ou le ton, seulement un problème factuel), sinon soi-même avec la même liste ; disposition montrer ou corriger
9. **validation des textes** (`validate`, obligatoire, 👤 auteur) : afficher chaque texte choisi dans le message final du tour, fini sur « Regardez, puis dites go ou donnez votre choix » ; au tour suivant (sauf réponse déjà donnée), un bloc par élément avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) : approuver, révision ciblée, garder l'original ; une réponse peut tout approuver ; attendre et citer avec --answer ; révision ciblée : flow.py back rewrite (la version révisée demande une nouvelle approbation) ; autre objectif ou positionnement : flow.py back goal ou flow.py back positioning ; le silence, une génération réussie ou « continue » n'approuvent rien
10. **texte de bannière** (`banner_copy`, sautable avec une raison) : reprendre le texte approuvé ou fourni ; s'il manque, proposer un texte de bannière vrai, cohérent avec la direction choisie, sans slogan qui promet un résultat non prouvé ; demander seulement le message, les éléments visuels requis ou les préférences essentiels qui manquent (outil de question natif : clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; 3 questions courtes au plus) ; sauter si la bannière n'est pas demandée ou n'aura aucun texte
11. **contrôle du texte de bannière** (`banner_check`, sautable avec une raison) : lancer scripts/check_post.py sur le texte de bannière et corriger tout défaut avant de générer ; sauter seulement si la bannière n'est pas demandée ou n'a aucun texte
12. **relecture du texte de bannière** (`banner_review`, sautable avec une raison) : relecture du contrat (references/reviewer.md) sur le texte de bannière, par un sous-agent si possible, en lui passant les lignes écrites ou validées par l'auteur dans la conversation (jamais à changer pour le style ou le ton, seulement un problème factuel), sinon soi-même ; disposition montrer ou corriger ; sauter seulement si la bannière n'est pas demandée ou n'a aucun texte
13. **bannière** (`banner`, sautable avec une raison) : créer ou modifier la bannière avec l'outil d'image s'il existe, sans validation préalable ni simple prompt à la place ; pour une modification, fournir l'image existante ; vérifier le format de bannière de profil personnel si la navigation est possible, sinon dire l'hypothèse ; texte loin du portrait et des bords ; inspecter le résultat (texte lisible et exact, contraste, recadrage), corriger un défaut concret sans boucle sans fin ; sans outil ou échec : brief étiqueté comme brief ; jamais d'envoi vers BarakaSocial ou LinkedIn ; sauter si la bannière n'est pas demandée
14. **validation de la bannière** (`banner_ok`, sautable avec une raison, 👤 auteur, sautable sans citation si la condition est remplie) : montrer la bannière (ou le brief) dans le message final du tour, fini sur « Regardez, puis dites go ou donnez votre choix » ; au tour suivant (sauf réponse déjà donnée), demander approuver, révision ou garder l'original avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) ; attendre et citer avec --answer ; révision de l'image : flow.py back banner ; révision du texte : flow.py back banner_copy ; une révision demande une nouvelle approbation ; bannière non demandée : sauter sans citation avec la raison
15. **livraison** (`handoff`, obligatoire) : tableau Élément | Statut | Livrable | Action manuelle avec les seuls éléments choisis (approuvé, original gardé, en attente ; un brief reste un brief), titre et À propos exacts dans des blocs de code texte séparés sous le tableau, fichier de bannière réel sans lien inventé ; rappel : rien n'a été changé dans BarakaSocial ni sur LinkedIn, à appliquer soi-même ; finir le tour sur « Regardez, puis dites go ou donnez votre choix »
16. **suite** (`next`, obligatoire, 👤 auteur) : une question, la recommandée en premier, plus « m'arrêter là » : trouver un sujet qui soutient le nouveau positionnement (linkedin-topic-finder), écrire un post (linkedin-post-writer), un autre élément du profil ; mode analyse : aussi réécrire les éléments analysés (flow.py start rewrite) ; outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) ; si un contenu à lire précède, finir le tour sur le contenu et poser la carte au tour suivant ; citer le choix (--answer) ; un autre élément : flow.py back scope sans valider cette étape (modes rewrite et analyse) ou flow.py start rewrite (mode bannière) ; réécrire après l'analyse : done en citant, puis flow.py start rewrite ; autre skill ou « m'arrêter là » : done en citant le choix, puis charger le skill choisi ; suites déclarées dans flow.json (choices) : les écrire à la fin du message avec flow.py offer \<ids\> (la recommandée en premier, seulement celles qui ont du sens), puis valider avec flow.py done next --choice \<id ou numéro\> --answer « ses mots » ; go n'est pas un choix (il ouvre la carte) ; un retour déclaré passe par --choice, le script revient lui-même à l'étape ; aucune autre suite ; remember (Retenir une préférence) seulement quand l'auteur a dit une préférence durable ou corrigé la forme d'un texte de ce skill pendant le parcours, jamais écrite ici

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `topic` · Trouver un sujet pour ce positionnement (Topic Finder) : passe la main à `linkedin-topic-finder`
- `write` · Écrire un post (Post Writer) : passe la main à `linkedin-post-writer`
- `element` · Un autre élément du profil : retour à l'étape `scope`
- `rewrite` · Réécrire un élément du profil : nouveau parcours en mode `rewrite`
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours

## Mode `banner` · bannière seule (9 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start banner`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Profile Optimizer · banner" as skill {
        state "👤 1. objectif" as s_goal
        state "2. matière" as s_material
        state "3. texte de bannière" as s_banner_copy
        state "4. contrôle du texte de bannière" as s_banner_check
        state "5. relecture du texte de bannière" as s_banner_review
        state "6. bannière" as s_banner
        state "👤 7. validation de la bannière" as s_banner_ok
        state "8. livraison" as s_handoff
        state "👤 9. suite" as s_next
        [*] --> s_goal
        s_goal --> s_material
        s_material --> s_banner_copy
        s_banner_copy --> s_banner_check
        s_banner_check --> s_banner_review
        s_banner_review --> s_banner
        s_banner --> s_banner_ok
        s_banner_ok --> s_handoff
        s_handoff --> s_next
        s_banner_ok --> s_banner : boucle
        s_banner_ok --> s_banner_copy : boucle
        s_banner_ok --> s_goal : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Topic Finder" as k_topic_finder
    suite --> k_topic_finder : Trouver un sujet pour ce positionnement (Topic Finder)
    state "Post Writer" as k_post_writer
    suite --> k_post_writer : Écrire un post (Post Writer)
    suite --> skill : Réécrire un élément du profil (nouveau parcours rewrite)
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_goal,s_banner_copy,s_banner_check,s_banner_review,s_banner,s_banner_ok optional
```

Boucles : 7. banner_ok vers 6. banner, 3. banner_copy, 1. goal.

1. **objectif** (`goal`, sautable avec une raison, 👤 auteur, sautable sans citation si la condition est remplie) : objectif déjà dit : done en le citant ; s'il manque et compte pour la revue, demander « Qu'aimeriez-vous d'abord que votre profil LinkedIn vous aide à obtenir ? » (clients ou missions, emploi salarié, réputation, attirer des candidats, partenaires ou opportunités, clarifier sans but commercial, texte libre), puis seulement les précisions utiles du chemin ; une décision à la fois ou 3 questions courtes liées au plus ; s'arrêter dès qu'on en sait assez ; plusieurs objectifs : demander la priorité seulement si un arbitrage l'exige ; visibilité ou abonnés : clarifier ce qu'elle doit apporter ; options selon la limite réelle de l'outil ; outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), carte directe si rien n'est à lire avant ; finir le tour et attendre (cité avec --answer) ; ne jamais le déduire du métier ; objectif sans effet sur la demande (ex. bannière déjà briefée) : sauter sans citation avec la raison
2. **matière** (`material`, obligatoire) : partir des sections collées ou des captures ou de get_linkedin_profile sur demande (base BarakaSocial, pas LinkedIn en direct ; dire lastRetrievedAt ou date inconnue) ; get_config_profile seulement si demandé ou déjà autorisé ; un lien seul n'est pas une lecture ; ce qui n'est pas vu est « non évalué » ; versions collée et stockée différentes : suivre la version choisie, sinon demander laquelle avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) et attendre ; bannière à modifier : obtenir l'image réelle (pas l'avatar), sinon la demander ou proposer une nouvelle bannière
3. **texte de bannière** (`banner_copy`, sautable avec une raison) : reprendre le texte approuvé ou fourni ; s'il manque, proposer un texte de bannière vrai, cohérent avec la direction choisie, sans slogan qui promet un résultat non prouvé ; demander seulement le message, les éléments visuels requis ou les préférences essentiels qui manquent (outil de question natif : clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; 3 questions courtes au plus) ; sauter si la bannière n'est pas demandée ou n'aura aucun texte
4. **contrôle du texte de bannière** (`banner_check`, sautable avec une raison) : lancer scripts/check_post.py sur le texte de bannière et corriger tout défaut avant de générer ; sauter seulement si la bannière n'est pas demandée ou n'a aucun texte
5. **relecture du texte de bannière** (`banner_review`, sautable avec une raison) : relecture du contrat (references/reviewer.md) sur le texte de bannière, par un sous-agent si possible, en lui passant les lignes écrites ou validées par l'auteur dans la conversation (jamais à changer pour le style ou le ton, seulement un problème factuel), sinon soi-même ; disposition montrer ou corriger ; sauter seulement si la bannière n'est pas demandée ou n'a aucun texte
6. **bannière** (`banner`, sautable avec une raison) : créer ou modifier la bannière avec l'outil d'image s'il existe, sans validation préalable ni simple prompt à la place ; pour une modification, fournir l'image existante ; vérifier le format de bannière de profil personnel si la navigation est possible, sinon dire l'hypothèse ; texte loin du portrait et des bords ; inspecter le résultat (texte lisible et exact, contraste, recadrage), corriger un défaut concret sans boucle sans fin ; sans outil ou échec : brief étiqueté comme brief ; jamais d'envoi vers BarakaSocial ou LinkedIn ; sauter si la bannière n'est pas demandée
7. **validation de la bannière** (`banner_ok`, sautable avec une raison, 👤 auteur, sautable sans citation si la condition est remplie) : montrer la bannière (ou le brief) dans le message final du tour, fini sur « Regardez, puis dites go ou donnez votre choix » ; au tour suivant (sauf réponse déjà donnée), demander approuver, révision ou garder l'original avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) ; attendre et citer avec --answer ; révision de l'image : flow.py back banner ; révision du texte : flow.py back banner_copy ; une révision demande une nouvelle approbation ; bannière non demandée : sauter sans citation avec la raison
8. **livraison** (`handoff`, obligatoire) : tableau Élément | Statut | Livrable | Action manuelle avec les seuls éléments choisis (approuvé, original gardé, en attente ; un brief reste un brief), titre et À propos exacts dans des blocs de code texte séparés sous le tableau, fichier de bannière réel sans lien inventé ; rappel : rien n'a été changé dans BarakaSocial ni sur LinkedIn, à appliquer soi-même ; finir le tour sur « Regardez, puis dites go ou donnez votre choix »
9. **suite** (`next`, obligatoire, 👤 auteur) : une question, la recommandée en premier, plus « m'arrêter là » : trouver un sujet qui soutient le nouveau positionnement (linkedin-topic-finder), écrire un post (linkedin-post-writer), un autre élément du profil ; mode analyse : aussi réécrire les éléments analysés (flow.py start rewrite) ; outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) ; si un contenu à lire précède, finir le tour sur le contenu et poser la carte au tour suivant ; citer le choix (--answer) ; un autre élément : flow.py back scope sans valider cette étape (modes rewrite et analyse) ou flow.py start rewrite (mode bannière) ; réécrire après l'analyse : done en citant, puis flow.py start rewrite ; autre skill ou « m'arrêter là » : done en citant le choix, puis charger le skill choisi ; suites déclarées dans flow.json (choices) : les écrire à la fin du message avec flow.py offer \<ids\> (la recommandée en premier, seulement celles qui ont du sens), puis valider avec flow.py done next --choice \<id ou numéro\> --answer « ses mots » ; go n'est pas un choix (il ouvre la carte) ; un retour déclaré passe par --choice, le script revient lui-même à l'étape ; aucune autre suite ; remember (Retenir une préférence) seulement quand l'auteur a dit une préférence durable ou corrigé la forme d'un texte de ce skill pendant le parcours, jamais écrite ici

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `topic` · Trouver un sujet pour ce positionnement (Topic Finder) : passe la main à `linkedin-topic-finder`
- `write` · Écrire un post (Post Writer) : passe la main à `linkedin-post-writer`
- `rewrite` · Réécrire un élément du profil : nouveau parcours en mode `rewrite`
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours

## Mode `analysis` · analyse seule (5 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start analysis`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Profile Optimizer · analysis" as skill {
        state "👤 1. éléments" as s_scope
        state "👤 2. objectif" as s_goal
        state "3. matière" as s_material
        state "4. diagnostic" as s_diagnosis
        state "👤 5. suite" as s_next
        [*] --> s_scope
        s_scope --> s_goal
        s_goal --> s_material
        s_material --> s_diagnosis
        s_diagnosis --> s_next
        s_next --> s_scope : boucle
        s_next --> s_goal : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Topic Finder" as k_topic_finder
    suite --> k_topic_finder : Trouver un sujet pour ce positionnement (Topic Finder)
    state "Post Writer" as k_post_writer
    suite --> k_post_writer : Écrire un post (Post Writer)
    suite --> skill : Un autre élément du profil (retour à 1. éléments)
    suite --> skill : Réécrire un élément du profil (nouveau parcours rewrite)
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_goal optional
```

Boucles : 5. next vers 1. scope, 2. goal.

1. **éléments** (`scope`, obligatoire, 👤 auteur) : la demande dit déjà les éléments (titre, À propos, bannière ou combinaison) : faire done en la citant, sans redemander ; sinon demander quels éléments améliorer avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), plusieurs choix, carte directe si rien n'est à lire avant ; finir le tour et attendre (cité avec --answer) ; ordre conseillé titre, puis À propos, puis bannière, sauf ordre demandé ; expérience et autres sections = preuves, pas des cibles ; retouche du portrait hors périmètre
2. **objectif** (`goal`, sautable avec une raison, 👤 auteur, sautable sans citation si la condition est remplie) : objectif déjà dit : done en le citant ; s'il manque et compte pour la revue, demander « Qu'aimeriez-vous d'abord que votre profil LinkedIn vous aide à obtenir ? » (clients ou missions, emploi salarié, réputation, attirer des candidats, partenaires ou opportunités, clarifier sans but commercial, texte libre), puis seulement les précisions utiles du chemin ; une décision à la fois ou 3 questions courtes liées au plus ; s'arrêter dès qu'on en sait assez ; plusieurs objectifs : demander la priorité seulement si un arbitrage l'exige ; visibilité ou abonnés : clarifier ce qu'elle doit apporter ; options selon la limite réelle de l'outil ; outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), carte directe si rien n'est à lire avant ; finir le tour et attendre (cité avec --answer) ; ne jamais le déduire du métier ; objectif sans effet sur la demande (ex. bannière déjà briefée) : sauter sans citation avec la raison
3. **matière** (`material`, obligatoire) : partir des sections collées ou des captures ou de get_linkedin_profile sur demande (base BarakaSocial, pas LinkedIn en direct ; dire lastRetrievedAt ou date inconnue) ; get_config_profile seulement si demandé ou déjà autorisé ; un lien seul n'est pas une lecture ; ce qui n'est pas vu est « non évalué » ; versions collée et stockée différentes : suivre la version choisie, sinon demander laquelle avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) et attendre ; bannière à modifier : obtenir l'image réelle (pas l'avatar), sinon la demander ou proposer une nouvelle bannière
4. **diagnostic** (`diagnosis`, obligatoire) : dire ce que le profil communique face à l'objectif (interprétation étiquetée), évaluer clarté, précision, preuves, cohérence entre sections, prochaine action, avec extraits exacts ou détails visuels vus ; garder ce qui marche ; sans score arbitraire ; mode analyse : constats seulement, sans réécriture ni image ; repérer tout décalage de positionnement important (public, offre, rôle)
5. **suite** (`next`, obligatoire, 👤 auteur) : une question, la recommandée en premier, plus « m'arrêter là » : trouver un sujet qui soutient le nouveau positionnement (linkedin-topic-finder), écrire un post (linkedin-post-writer), un autre élément du profil ; mode analyse : aussi réécrire les éléments analysés (flow.py start rewrite) ; outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) ; si un contenu à lire précède, finir le tour sur le contenu et poser la carte au tour suivant ; citer le choix (--answer) ; un autre élément : flow.py back scope sans valider cette étape (modes rewrite et analyse) ou flow.py start rewrite (mode bannière) ; réécrire après l'analyse : done en citant, puis flow.py start rewrite ; autre skill ou « m'arrêter là » : done en citant le choix, puis charger le skill choisi ; suites déclarées dans flow.json (choices) : les écrire à la fin du message avec flow.py offer \<ids\> (la recommandée en premier, seulement celles qui ont du sens), puis valider avec flow.py done next --choice \<id ou numéro\> --answer « ses mots » ; go n'est pas un choix (il ouvre la carte) ; un retour déclaré passe par --choice, le script revient lui-même à l'étape ; aucune autre suite ; remember (Retenir une préférence) seulement quand l'auteur a dit une préférence durable ou corrigé la forme d'un texte de ce skill pendant le parcours, jamais écrite ici

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `topic` · Trouver un sujet pour ce positionnement (Topic Finder) : passe la main à `linkedin-topic-finder`
- `write` · Écrire un post (Post Writer) : passe la main à `linkedin-post-writer`
- `element` · Un autre élément du profil : retour à l'étape `scope`
- `rewrite` · Réécrire un élément du profil : nouveau parcours en mode `rewrite`
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours
