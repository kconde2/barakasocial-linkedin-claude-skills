# linkedin-post-analyzer

Workflow verrouillé de `linkedin-post-analyzer` : 7 modes. Page générée par `scripts/build_flow_diagrams.py` depuis `skills/linkedin-post-analyzer/scripts/flow.json` (ne pas la modifier à la main). Le script `scripts/flow.py` du skill refuse une étape tant que les précédentes ne sont pas faites ou sautées et affiche la ligne « Étape n/N ».

Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `ask` · choix du mode (invocation nue) (1 étape)

Démarrage : `python3 <skill-dir>/scripts/flow.py start ask`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Analyzer · ask" as skill {
        state "👤 1. portée" as s_scope
        [*] --> s_scope
        s_scope --> [*]
    }
    [*] --> skill
    skill --> [*]
```

Boucles : aucune.

1. **portée** (`scope`, obligatoire, 👤 auteur) : prendre le mode dans la demande explicite de l'auteur (citée avec --answer) ; mode routed : citer le choix fait chez le skill appelant (enregistré ici avec flow.py author) ; invocation nue : demander analyser seulement (sans enregistrement), analyser et proposer des corrections ici (sans enregistrement) ou enregistrer le diagnostic dans BarakaSocial (pas un post), texte libre permis, avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), carte directe car rien n'est à lire avant ; sans outil natif, une question courte numérotée ; finir le tour et attendre ; jamais d'enregistrement sur silence ou option présélectionnée

## Mode `analyze` · analyser seulement (11 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start analyze`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Analyzer · analyze" as skill {
        state "👤 1. portée" as s_scope
        state "2. connexion" as s_connect
        state "3. texte" as s_input
        state "4. critères" as s_criteria
        state "5. évaluation" as s_evaluate
        state "6. calcul" as s_preview
        state "7. pourquoi et qui agit" as s_signals
        state "8. rendu" as s_report
        state "👤 9. brouillon" as s_draft
        state "👤 10. image" as s_image
        state "👤 11. suite" as s_next
        [*] --> s_scope
        s_scope --> s_connect
        s_connect --> s_input
        s_input --> s_criteria
        s_criteria --> s_evaluate
        s_evaluate --> s_preview
        s_preview --> s_signals
        s_signals --> s_report
        s_report --> s_draft
        s_draft --> s_image
        s_image --> s_next
        s_draft --> s_input : boucle
        s_next --> s_draft : boucle
        s_next --> s_input : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Comment Writer · routed" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    k_comment_writer --> suite : retour
    state "Image Finder · routed" as k_image_finder
    suite --> k_image_finder : Image (Image Finder)
    k_image_finder --> suite : retour
    suite --> skill : Enregistrer quand même (retour à 9. brouillon)
    state "Post Writer" as k_post_writer
    suite --> k_post_writer : Correction ou reprise (Post Writer)
    state "Takeaway Line · routed" as k_takeaway_line
    suite --> k_takeaway_line : Phrase à emporter (Takeaway Line)
    k_takeaway_line --> suite : retour
    state "Post Compare Top · routed" as k_post_compare_top
    suite --> k_post_compare_top : Comparer à mes meilleurs posts (Post Compare Top)
    k_post_compare_top --> suite : retour
    suite --> skill : Réanalyser une version révisée (retour à 3. texte)
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_draft,s_image optional
```

Boucles : 9. draft vers 3. input ; 11. next vers 9. draft, 3. input.

1. **portée** (`scope`, obligatoire, 👤 auteur) : prendre le mode dans la demande explicite de l'auteur (citée avec --answer) ; mode routed : citer le choix fait chez le skill appelant (enregistré ici avec flow.py author) ; invocation nue : demander analyser seulement (sans enregistrement), analyser et proposer des corrections ici (sans enregistrement) ou enregistrer le diagnostic dans BarakaSocial (pas un post), texte libre permis, avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), carte directe car rien n'est à lire avant ; sans outil natif, une question courte numérotée ; finir le tour et attendre ; jamais d'enregistrement sur silence ou option présélectionnée
2. **connexion** (`connect`, obligatoire) : découvrir les outils BarakaSocial et leurs schémas, résoudre le compte ; compte ambigu : le demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) et attendre ; vérifier get_analysis_criteria et l'outil de calcul (ou get_post_analysis pour lire) ; s'il en manque un, dire ce qui manque, inviter à connecter BarakaSocial et s'arrêter (mode routed : rendre d'abord la main à l'appelant comme à l'étape retour, « pas d'analyse : BarakaSocial manque » ; puis flow.py stop --reason), jamais de score inventé
3. **texte** (`input`, obligatoire) : prendre le dernier texte fourni par l'auteur ou le post choisi via get_post dans ce compte, mots, sauts de ligne et URL intacts, notes internes exclues ; une révision différente du post distant est analysée comme content et signalée, sans écraser le distant ; texte manquant : le demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) et attendre ; entrée invalide : le dire, sans couper ni compléter en silence ; après une boucle, analyser la nouvelle version
4. **critères** (`criteria`, obligatoire) : appeler get_analysis_criteria pour cette analyse ; appliquer sa grille et le schéma de l'outil de calcul, sans grille figée ni champ inventé
5. **évaluation** (`evaluate`, obligatoire) : forces et faiblesse principale avec passages cités (promesse de l'accroche, progression, preuves, clarté, voix, fin selon la forme réelle) ; ne pas exiger d'anecdote pour chaque opinion ; contexte visuel absent signalé ; faits, affirmations, opinions et fiction distingués ; évaluation du client dans le schéma exigé ; plusieurs agents seulement si l'auteur le demande, une seule évaluation réconciliée
6. **calcul** (`preview`, obligatoire) : envoyer le texte exact et l'évaluation à preview_post_analysis ; rapporter seulement le score et les identifiants renvoyés ; en cas d'échec, dire qu'aucun score officiel n'a été obtenu, sans relancer à l'identique ni recalculer pour viser un meilleur score
7. **pourquoi et qui agit** (`signals`, obligatoire) : signaux du client à part du score, jamais envoyés au calcul : pas de pourquoi, pourquoi produit, abstrait sans personne qui agit, conseil au lecteur ; ne pas signaler un calcul d'argent brut, le timing ni un « vous » mis en situation ; citer le passage et donner une direction, sans rien inventer
8. **rendu** (`report`, obligatoire) : dans le message final du tour : version analysée, score réel et provenance, forces, faiblesse principale, suggestions par priorité, avertissements pourquoi et qui agit dans un bloc après le score, lien seulement s'il existe, diagnostic enregistré ou non ; version révisée seule dans un bloc de code si corrections ; mode direct : finir sur « Regardez, puis dites go ou donnez votre choix » (la carte d'enregistrement ou de suite vient au tour suivant)
9. **brouillon** (`draft`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : mode direct, juste après le rendu : connecteur BarakaSocial disponible et post prêt (ou version révisée ou l'auteur vient de demander l'enregistrement à la suite) : au tour suivant, demander en une carte (outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) : enregistrer ce texte exact en brouillon sans date (dire lequel : texte analysé ou version révisée) ou pas maintenant ; enregistrer seulement après un oui donné depuis cette question (cité avec --answer) : save_post en brouillon sans date, un brouillon existant transmis est mis à jour plutôt que dupliqué ; rapporter l'id du brouillon ; jamais publier ni programmer ; refus : sauter en citant l'auteur ; sauter sans citation, avec la raison dite à l'auteur, seulement quand : pas de connecteur (texte en bloc copiable, rien n'est enregistré), post à renforcer (l'enregistrement reste proposé à la suite), post déjà enregistré et inchangé (mode lecture : donner son id)
10. **image** (`image`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : un brouillon vient d'être enregistré ou mis à jour dans ce flow : toujours demander en une carte (outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), carte directe si rien n'est à lire avant) : trouver une image (linkedin-image-finder en mode routed, flow.py start routed dans son dossier, avec le post et l'id du brouillon pour associer l'image à ce brouillon sans en créer un second ; association seulement après un oui frais sur l'aperçu), pas d'image ou s'arrêter là ; citer la réponse donnée depuis cette question (--answer) ; jamais sauter sans citation après un brouillon enregistré ; Image Finder rend la main ici, puis l'étape suite ; « s'arrêter là » : done en citant puis flow.py stop --reason ; aucun brouillon enregistré dans ce flow (refus, pas de connecteur, post à renforcer, déjà enregistré) : sauter sans citation avec la raison « post non enregistré » ; transmettre sources, crédits, statut des droits et restrictions à Image Finder ; pour les droits inconnus il affiche l'avertissement en gras sur le visuel exact avant transfert et intègre le choix à l'envoi ; confirmation séparée après aperçu
11. **suite** (`next`, obligatoire, 👤 auteur) : une question, 2 à 4 suites, la recommandée en premier, plus « s'arrêter là », seulement celles qui ont du sens : brouillon enregistré : premier commentaire (linkedin-comment-writer en mode routed, avec le post et l'id du brouillon ; recommandé alors) ; prêt mais non enregistré : image (linkedin-image-finder en mode routed), enregistrer quand même (flow.py back draft) ; à renforcer : correction ou reprise (linkedin-post-writer), phrase à emporter (linkedin-takeaway-line en mode routed) si la fin en manque ; mode correct : autre tour de corrections ; réanalyser une version révisée ; outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) ; si un contenu à lire précède, finir le tour sur le contenu et poser la carte au tour suivant ; attendre le choix et le citer (--answer) ; boucles, sans valider cette étape : autre tour de corrections : flow.py back correct ; réanalyser : flow.py back input ; enregistrer : flow.py back draft ; un skill appelé en mode routed rend la main ici : ne pas valider cette étape avant son retour, puis reposer la question avec les suites restantes ; « s'arrêter là » ou linkedin-post-writer : done en citant le choix (puis charger linkedin-post-writer avec le post et les choix faits) ; suites déclarées dans flow.json (choices) : les écrire à la fin du message avec flow.py offer \<ids\> (la recommandée en premier, seulement celles qui ont du sens), puis valider avec flow.py done next --choice \<id ou numéro\> --answer « ses mots » ; go n'est pas un choix (il ouvre la carte) ; un retour déclaré passe par --choice, le script revient lui-même à l'étape ; aucune autre suite ; remember (Retenir une préférence) seulement quand l'auteur a dit une préférence durable ou corrigé la forme d'un texte de ce skill pendant le parcours, jamais écrite ici

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `image` · Image (Image Finder) : passe la main à `linkedin-image-finder` (routed), qui rend la main ici
- `save` · Enregistrer quand même : retour à l'étape `draft`
- `fix` · Correction ou reprise (Post Writer) : passe la main à `linkedin-post-writer`
- `takeaway` · Phrase à emporter (Takeaway Line) : passe la main à `linkedin-takeaway-line` (routed), qui rend la main ici
- `compare` · Comparer à mes meilleurs posts (Post Compare Top) : passe la main à `linkedin-post-compare-top` (routed), qui rend la main ici
- `reanalyze` · Réanalyser une version révisée : retour à l'étape `input`
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours

## Mode `correct` · analyser et corriger (14 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start correct`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Analyzer · correct" as skill {
        state "👤 1. portée" as s_scope
        state "2. connexion" as s_connect
        state "3. texte" as s_input
        state "4. critères" as s_criteria
        state "5. évaluation" as s_evaluate
        state "6. calcul" as s_preview
        state "7. pourquoi et qui agit" as s_signals
        state "8. corrections" as s_correct
        state "9. contrôle" as s_check
        state "10. relecture" as s_review
        state "11. rendu" as s_report
        state "👤 12. brouillon" as s_draft
        state "👤 13. image" as s_image
        state "👤 14. suite" as s_next
        [*] --> s_scope
        s_scope --> s_connect
        s_connect --> s_input
        s_input --> s_criteria
        s_criteria --> s_evaluate
        s_evaluate --> s_preview
        s_preview --> s_signals
        s_signals --> s_correct
        s_correct --> s_check
        s_check --> s_review
        s_review --> s_report
        s_report --> s_draft
        s_draft --> s_image
        s_image --> s_next
        s_draft --> s_correct : boucle
        s_draft --> s_input : boucle
        s_next --> s_draft : boucle
        s_next --> s_correct : boucle
        s_next --> s_input : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Comment Writer · routed" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    k_comment_writer --> suite : retour
    state "Image Finder · routed" as k_image_finder
    suite --> k_image_finder : Image (Image Finder)
    k_image_finder --> suite : retour
    suite --> skill : Enregistrer quand même (retour à 12. brouillon)
    state "Post Writer" as k_post_writer
    suite --> k_post_writer : Correction ou reprise (Post Writer)
    state "Takeaway Line · routed" as k_takeaway_line
    suite --> k_takeaway_line : Phrase à emporter (Takeaway Line)
    k_takeaway_line --> suite : retour
    state "Post Compare Top · routed" as k_post_compare_top
    suite --> k_post_compare_top : Comparer à mes meilleurs posts (Post Compare Top)
    k_post_compare_top --> suite : retour
    suite --> skill : Un autre tour de corrections (retour à 8. corrections)
    suite --> skill : Réanalyser une version révisée (retour à 3. texte)
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_draft,s_image optional
```

Boucles : 12. draft vers 8. correct, 3. input ; 14. next vers 12. draft, 8. correct, 3. input.

1. **portée** (`scope`, obligatoire, 👤 auteur) : prendre le mode dans la demande explicite de l'auteur (citée avec --answer) ; mode routed : citer le choix fait chez le skill appelant (enregistré ici avec flow.py author) ; invocation nue : demander analyser seulement (sans enregistrement), analyser et proposer des corrections ici (sans enregistrement) ou enregistrer le diagnostic dans BarakaSocial (pas un post), texte libre permis, avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), carte directe car rien n'est à lire avant ; sans outil natif, une question courte numérotée ; finir le tour et attendre ; jamais d'enregistrement sur silence ou option présélectionnée
2. **connexion** (`connect`, obligatoire) : découvrir les outils BarakaSocial et leurs schémas, résoudre le compte ; compte ambigu : le demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) et attendre ; vérifier get_analysis_criteria et l'outil de calcul (ou get_post_analysis pour lire) ; s'il en manque un, dire ce qui manque, inviter à connecter BarakaSocial et s'arrêter (mode routed : rendre d'abord la main à l'appelant comme à l'étape retour, « pas d'analyse : BarakaSocial manque » ; puis flow.py stop --reason), jamais de score inventé
3. **texte** (`input`, obligatoire) : prendre le dernier texte fourni par l'auteur ou le post choisi via get_post dans ce compte, mots, sauts de ligne et URL intacts, notes internes exclues ; une révision différente du post distant est analysée comme content et signalée, sans écraser le distant ; texte manquant : le demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) et attendre ; entrée invalide : le dire, sans couper ni compléter en silence ; après une boucle, analyser la nouvelle version
4. **critères** (`criteria`, obligatoire) : appeler get_analysis_criteria pour cette analyse ; appliquer sa grille et le schéma de l'outil de calcul, sans grille figée ni champ inventé
5. **évaluation** (`evaluate`, obligatoire) : forces et faiblesse principale avec passages cités (promesse de l'accroche, progression, preuves, clarté, voix, fin selon la forme réelle) ; ne pas exiger d'anecdote pour chaque opinion ; contexte visuel absent signalé ; faits, affirmations, opinions et fiction distingués ; évaluation du client dans le schéma exigé ; plusieurs agents seulement si l'auteur le demande, une seule évaluation réconciliée
6. **calcul** (`preview`, obligatoire) : envoyer le texte exact et l'évaluation à preview_post_analysis ; rapporter seulement le score et les identifiants renvoyés ; en cas d'échec, dire qu'aucun score officiel n'a été obtenu, sans relancer à l'identique ni recalculer pour viser un meilleur score
7. **pourquoi et qui agit** (`signals`, obligatoire) : signaux du client à part du score, jamais envoyés au calcul : pas de pourquoi, pourquoi produit, abstrait sans personne qui agit, conseil au lecteur ; ne pas signaler un calcul d'argent brut, le timing ni un « vous » mis en situation ; citer le passage et donner une direction, sans rien inventer
8. **corrections** (`correct`, obligatoire) : corriger seulement les passages demandés ; passages non précisés : les demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; si un contenu à lire précède, finir le tour sur le contenu et poser la carte au tour suivant) et attendre ; chaque changement lié à un constat ; faits, choix de l'auteur et passages hors périmètre intacts ; version révisée étiquetée à part (le score d'origine ne s'y applique pas) ; jamais d'événement, chiffre, citation ou résultat inventé
9. **contrôle** (`check`, obligatoire) : lancer scripts/check_post.py --hook sur la version révisée (et lint_post si BarakaSocial est connecté) ; corriger tout défaut avant d'afficher
10. **relecture** (`review`, obligatoire) : relecture du contrat (references/reviewer.md) par un sous-agent si possible, en lui passant les lignes écrites ou validées par l'auteur dans la conversation (jamais à changer pour le style ou le ton, seulement un problème factuel), sinon soi-même avec la même liste ; disposition montrer ou corriger
11. **rendu** (`report`, obligatoire) : dans le message final du tour : version analysée, score réel et provenance, forces, faiblesse principale, suggestions par priorité, avertissements pourquoi et qui agit dans un bloc après le score, lien seulement s'il existe, diagnostic enregistré ou non ; version révisée seule dans un bloc de code si corrections ; mode direct : finir sur « Regardez, puis dites go ou donnez votre choix » (la carte d'enregistrement ou de suite vient au tour suivant)
12. **brouillon** (`draft`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : mode direct, juste après le rendu : connecteur BarakaSocial disponible et post prêt (ou version révisée ou l'auteur vient de demander l'enregistrement à la suite) : au tour suivant, demander en une carte (outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) : enregistrer ce texte exact en brouillon sans date (dire lequel : texte analysé ou version révisée) ou pas maintenant ; enregistrer seulement après un oui donné depuis cette question (cité avec --answer) : save_post en brouillon sans date, un brouillon existant transmis est mis à jour plutôt que dupliqué ; rapporter l'id du brouillon ; jamais publier ni programmer ; refus : sauter en citant l'auteur ; sauter sans citation, avec la raison dite à l'auteur, seulement quand : pas de connecteur (texte en bloc copiable, rien n'est enregistré), post à renforcer (l'enregistrement reste proposé à la suite), post déjà enregistré et inchangé (mode lecture : donner son id)
13. **image** (`image`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : un brouillon vient d'être enregistré ou mis à jour dans ce flow : toujours demander en une carte (outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), carte directe si rien n'est à lire avant) : trouver une image (linkedin-image-finder en mode routed, flow.py start routed dans son dossier, avec le post et l'id du brouillon pour associer l'image à ce brouillon sans en créer un second ; association seulement après un oui frais sur l'aperçu), pas d'image ou s'arrêter là ; citer la réponse donnée depuis cette question (--answer) ; jamais sauter sans citation après un brouillon enregistré ; Image Finder rend la main ici, puis l'étape suite ; « s'arrêter là » : done en citant puis flow.py stop --reason ; aucun brouillon enregistré dans ce flow (refus, pas de connecteur, post à renforcer, déjà enregistré) : sauter sans citation avec la raison « post non enregistré » ; transmettre sources, crédits, statut des droits et restrictions à Image Finder ; pour les droits inconnus il affiche l'avertissement en gras sur le visuel exact avant transfert et intègre le choix à l'envoi ; confirmation séparée après aperçu
14. **suite** (`next`, obligatoire, 👤 auteur) : une question, 2 à 4 suites, la recommandée en premier, plus « s'arrêter là », seulement celles qui ont du sens : brouillon enregistré : premier commentaire (linkedin-comment-writer en mode routed, avec le post et l'id du brouillon ; recommandé alors) ; prêt mais non enregistré : image (linkedin-image-finder en mode routed), enregistrer quand même (flow.py back draft) ; à renforcer : correction ou reprise (linkedin-post-writer), phrase à emporter (linkedin-takeaway-line en mode routed) si la fin en manque ; mode correct : autre tour de corrections ; réanalyser une version révisée ; outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) ; si un contenu à lire précède, finir le tour sur le contenu et poser la carte au tour suivant ; attendre le choix et le citer (--answer) ; boucles, sans valider cette étape : autre tour de corrections : flow.py back correct ; réanalyser : flow.py back input ; enregistrer : flow.py back draft ; un skill appelé en mode routed rend la main ici : ne pas valider cette étape avant son retour, puis reposer la question avec les suites restantes ; « s'arrêter là » ou linkedin-post-writer : done en citant le choix (puis charger linkedin-post-writer avec le post et les choix faits) ; suites déclarées dans flow.json (choices) : les écrire à la fin du message avec flow.py offer \<ids\> (la recommandée en premier, seulement celles qui ont du sens), puis valider avec flow.py done next --choice \<id ou numéro\> --answer « ses mots » ; go n'est pas un choix (il ouvre la carte) ; un retour déclaré passe par --choice, le script revient lui-même à l'étape ; aucune autre suite ; remember (Retenir une préférence) seulement quand l'auteur a dit une préférence durable ou corrigé la forme d'un texte de ce skill pendant le parcours, jamais écrite ici

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `image` · Image (Image Finder) : passe la main à `linkedin-image-finder` (routed), qui rend la main ici
- `save` · Enregistrer quand même : retour à l'étape `draft`
- `fix` · Correction ou reprise (Post Writer) : passe la main à `linkedin-post-writer`
- `takeaway` · Phrase à emporter (Takeaway Line) : passe la main à `linkedin-takeaway-line` (routed), qui rend la main ici
- `compare` · Comparer à mes meilleurs posts (Post Compare Top) : passe la main à `linkedin-post-compare-top` (routed), qui rend la main ici
- `more_fixes` · Un autre tour de corrections : retour à l'étape `correct`
- `reanalyze` · Réanalyser une version révisée : retour à l'étape `input`
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours

## Mode `save` · enregistrer le diagnostic (11 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start save`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Analyzer · save" as skill {
        state "👤 1. portée" as s_scope
        state "2. connexion" as s_connect
        state "3. texte" as s_input
        state "4. critères" as s_criteria
        state "5. évaluation" as s_evaluate
        state "👤 6. enregistrement du diagnostic" as s_submit
        state "7. pourquoi et qui agit" as s_signals
        state "8. rendu" as s_report
        state "👤 9. brouillon" as s_draft
        state "👤 10. image" as s_image
        state "👤 11. suite" as s_next
        [*] --> s_scope
        s_scope --> s_connect
        s_connect --> s_input
        s_input --> s_criteria
        s_criteria --> s_evaluate
        s_evaluate --> s_submit
        s_submit --> s_signals
        s_signals --> s_report
        s_report --> s_draft
        s_draft --> s_image
        s_image --> s_next
        s_draft --> s_input : boucle
        s_next --> s_draft : boucle
        s_next --> s_input : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Comment Writer · routed" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    k_comment_writer --> suite : retour
    state "Image Finder · routed" as k_image_finder
    suite --> k_image_finder : Image (Image Finder)
    k_image_finder --> suite : retour
    suite --> skill : Enregistrer quand même (retour à 9. brouillon)
    state "Post Writer" as k_post_writer
    suite --> k_post_writer : Correction ou reprise (Post Writer)
    state "Takeaway Line · routed" as k_takeaway_line
    suite --> k_takeaway_line : Phrase à emporter (Takeaway Line)
    k_takeaway_line --> suite : retour
    state "Post Compare Top · routed" as k_post_compare_top
    suite --> k_post_compare_top : Comparer à mes meilleurs posts (Post Compare Top)
    k_post_compare_top --> suite : retour
    suite --> skill : Réanalyser une version révisée (retour à 3. texte)
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_submit,s_draft,s_image optional
```

Boucles : 9. draft vers 3. input ; 11. next vers 9. draft, 3. input.

1. **portée** (`scope`, obligatoire, 👤 auteur) : prendre le mode dans la demande explicite de l'auteur (citée avec --answer) ; mode routed : citer le choix fait chez le skill appelant (enregistré ici avec flow.py author) ; invocation nue : demander analyser seulement (sans enregistrement), analyser et proposer des corrections ici (sans enregistrement) ou enregistrer le diagnostic dans BarakaSocial (pas un post), texte libre permis, avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), carte directe car rien n'est à lire avant ; sans outil natif, une question courte numérotée ; finir le tour et attendre ; jamais d'enregistrement sur silence ou option présélectionnée
2. **connexion** (`connect`, obligatoire) : découvrir les outils BarakaSocial et leurs schémas, résoudre le compte ; compte ambigu : le demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) et attendre ; vérifier get_analysis_criteria et l'outil de calcul (ou get_post_analysis pour lire) ; s'il en manque un, dire ce qui manque, inviter à connecter BarakaSocial et s'arrêter (mode routed : rendre d'abord la main à l'appelant comme à l'étape retour, « pas d'analyse : BarakaSocial manque » ; puis flow.py stop --reason), jamais de score inventé
3. **texte** (`input`, obligatoire) : prendre le dernier texte fourni par l'auteur ou le post choisi via get_post dans ce compte, mots, sauts de ligne et URL intacts, notes internes exclues ; une révision différente du post distant est analysée comme content et signalée, sans écraser le distant ; texte manquant : le demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) et attendre ; entrée invalide : le dire, sans couper ni compléter en silence ; après une boucle, analyser la nouvelle version
4. **critères** (`criteria`, obligatoire) : appeler get_analysis_criteria pour cette analyse ; appliquer sa grille et le schéma de l'outil de calcul, sans grille figée ni champ inventé
5. **évaluation** (`evaluate`, obligatoire) : forces et faiblesse principale avec passages cités (promesse de l'accroche, progression, preuves, clarté, voix, fin selon la forme réelle) ; ne pas exiger d'anecdote pour chaque opinion ; contexte visuel absent signalé ; faits, affirmations, opinions et fiction distingués ; évaluation du client dans le schéma exigé ; plusieurs agents seulement si l'auteur le demande, une seule évaluation réconciliée
6. **enregistrement du diagnostic** (`submit`, sautable avec une raison, 👤 auteur, accord frais) : la demande initiale ne suffit pas : juste avant l'appel, demander un oui frais pour enregistrer ce diagnostic de ce texte exact (outil de question natif, clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; si un contenu à lire précède, finir le tour sur le contenu et poser la carte au tour suivant), finir le tour et attendre ; puis submit_post_analysis avec content ou postId (un seul), le oui cité avec --answer ; avant postId, vérifier que le texte distant est identique ; soumission incertaine : vérifier avant de relancer, sinon dire l'incertitude et s'arrêter ; refus : sauter en citant l'auteur
7. **pourquoi et qui agit** (`signals`, obligatoire) : signaux du client à part du score, jamais envoyés au calcul : pas de pourquoi, pourquoi produit, abstrait sans personne qui agit, conseil au lecteur ; ne pas signaler un calcul d'argent brut, le timing ni un « vous » mis en situation ; citer le passage et donner une direction, sans rien inventer
8. **rendu** (`report`, obligatoire) : dans le message final du tour : version analysée, score réel et provenance, forces, faiblesse principale, suggestions par priorité, avertissements pourquoi et qui agit dans un bloc après le score, lien seulement s'il existe, diagnostic enregistré ou non ; version révisée seule dans un bloc de code si corrections ; mode direct : finir sur « Regardez, puis dites go ou donnez votre choix » (la carte d'enregistrement ou de suite vient au tour suivant)
9. **brouillon** (`draft`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : mode direct, juste après le rendu : connecteur BarakaSocial disponible et post prêt (ou version révisée ou l'auteur vient de demander l'enregistrement à la suite) : au tour suivant, demander en une carte (outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) : enregistrer ce texte exact en brouillon sans date (dire lequel : texte analysé ou version révisée) ou pas maintenant ; enregistrer seulement après un oui donné depuis cette question (cité avec --answer) : save_post en brouillon sans date, un brouillon existant transmis est mis à jour plutôt que dupliqué ; rapporter l'id du brouillon ; jamais publier ni programmer ; refus : sauter en citant l'auteur ; sauter sans citation, avec la raison dite à l'auteur, seulement quand : pas de connecteur (texte en bloc copiable, rien n'est enregistré), post à renforcer (l'enregistrement reste proposé à la suite), post déjà enregistré et inchangé (mode lecture : donner son id)
10. **image** (`image`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : un brouillon vient d'être enregistré ou mis à jour dans ce flow : toujours demander en une carte (outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), carte directe si rien n'est à lire avant) : trouver une image (linkedin-image-finder en mode routed, flow.py start routed dans son dossier, avec le post et l'id du brouillon pour associer l'image à ce brouillon sans en créer un second ; association seulement après un oui frais sur l'aperçu), pas d'image ou s'arrêter là ; citer la réponse donnée depuis cette question (--answer) ; jamais sauter sans citation après un brouillon enregistré ; Image Finder rend la main ici, puis l'étape suite ; « s'arrêter là » : done en citant puis flow.py stop --reason ; aucun brouillon enregistré dans ce flow (refus, pas de connecteur, post à renforcer, déjà enregistré) : sauter sans citation avec la raison « post non enregistré » ; transmettre sources, crédits, statut des droits et restrictions à Image Finder ; pour les droits inconnus il affiche l'avertissement en gras sur le visuel exact avant transfert et intègre le choix à l'envoi ; confirmation séparée après aperçu
11. **suite** (`next`, obligatoire, 👤 auteur) : une question, 2 à 4 suites, la recommandée en premier, plus « s'arrêter là », seulement celles qui ont du sens : brouillon enregistré : premier commentaire (linkedin-comment-writer en mode routed, avec le post et l'id du brouillon ; recommandé alors) ; prêt mais non enregistré : image (linkedin-image-finder en mode routed), enregistrer quand même (flow.py back draft) ; à renforcer : correction ou reprise (linkedin-post-writer), phrase à emporter (linkedin-takeaway-line en mode routed) si la fin en manque ; mode correct : autre tour de corrections ; réanalyser une version révisée ; outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) ; si un contenu à lire précède, finir le tour sur le contenu et poser la carte au tour suivant ; attendre le choix et le citer (--answer) ; boucles, sans valider cette étape : autre tour de corrections : flow.py back correct ; réanalyser : flow.py back input ; enregistrer : flow.py back draft ; un skill appelé en mode routed rend la main ici : ne pas valider cette étape avant son retour, puis reposer la question avec les suites restantes ; « s'arrêter là » ou linkedin-post-writer : done en citant le choix (puis charger linkedin-post-writer avec le post et les choix faits) ; suites déclarées dans flow.json (choices) : les écrire à la fin du message avec flow.py offer \<ids\> (la recommandée en premier, seulement celles qui ont du sens), puis valider avec flow.py done next --choice \<id ou numéro\> --answer « ses mots » ; go n'est pas un choix (il ouvre la carte) ; un retour déclaré passe par --choice, le script revient lui-même à l'étape ; aucune autre suite ; remember (Retenir une préférence) seulement quand l'auteur a dit une préférence durable ou corrigé la forme d'un texte de ce skill pendant le parcours, jamais écrite ici

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `image` · Image (Image Finder) : passe la main à `linkedin-image-finder` (routed), qui rend la main ici
- `save` · Enregistrer quand même : retour à l'étape `draft`
- `fix` · Correction ou reprise (Post Writer) : passe la main à `linkedin-post-writer`
- `takeaway` · Phrase à emporter (Takeaway Line) : passe la main à `linkedin-takeaway-line` (routed), qui rend la main ici
- `compare` · Comparer à mes meilleurs posts (Post Compare Top) : passe la main à `linkedin-post-compare-top` (routed), qui rend la main ici
- `reanalyze` · Réanalyser une version révisée : retour à l'étape `input`
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours

## Mode `read` · lire un diagnostic existant (7 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start read`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Analyzer · read" as skill {
        state "👤 1. portée" as s_scope
        state "2. connexion" as s_connect
        state "3. lecture du diagnostic" as s_read
        state "4. rendu" as s_report
        state "👤 5. brouillon" as s_draft
        state "👤 6. image" as s_image
        state "👤 7. suite" as s_next
        [*] --> s_scope
        s_scope --> s_connect
        s_connect --> s_read
        s_read --> s_report
        s_report --> s_draft
        s_draft --> s_image
        s_image --> s_next
        s_next --> s_draft : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Comment Writer · routed" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    k_comment_writer --> suite : retour
    state "Image Finder · routed" as k_image_finder
    suite --> k_image_finder : Image (Image Finder)
    k_image_finder --> suite : retour
    suite --> skill : Enregistrer quand même (retour à 5. brouillon)
    state "Post Writer" as k_post_writer
    suite --> k_post_writer : Correction ou reprise (Post Writer)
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
    class s_draft,s_image optional
```

Boucles : 7. next vers 5. draft.

1. **portée** (`scope`, obligatoire, 👤 auteur) : prendre le mode dans la demande explicite de l'auteur (citée avec --answer) ; mode routed : citer le choix fait chez le skill appelant (enregistré ici avec flow.py author) ; invocation nue : demander analyser seulement (sans enregistrement), analyser et proposer des corrections ici (sans enregistrement) ou enregistrer le diagnostic dans BarakaSocial (pas un post), texte libre permis, avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), carte directe car rien n'est à lire avant ; sans outil natif, une question courte numérotée ; finir le tour et attendre ; jamais d'enregistrement sur silence ou option présélectionnée
2. **connexion** (`connect`, obligatoire) : découvrir les outils BarakaSocial et leurs schémas, résoudre le compte ; compte ambigu : le demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) et attendre ; vérifier get_analysis_criteria et l'outil de calcul (ou get_post_analysis pour lire) ; s'il en manque un, dire ce qui manque, inviter à connecter BarakaSocial et s'arrêter (mode routed : rendre d'abord la main à l'appelant comme à l'étape retour, « pas d'analyse : BarakaSocial manque » ; puis flow.py stop --reason), jamais de score inventé
3. **lecture du diagnostic** (`read`, obligatoire) : get_post_analysis pour le post nommé ; rapporter sa provenance et sa fraîcheur ; ne pas relancer d'analyse en silence
4. **rendu** (`report`, obligatoire) : dans le message final du tour : version analysée, score réel et provenance, forces, faiblesse principale, suggestions par priorité, avertissements pourquoi et qui agit dans un bloc après le score, lien seulement s'il existe, diagnostic enregistré ou non ; version révisée seule dans un bloc de code si corrections ; mode direct : finir sur « Regardez, puis dites go ou donnez votre choix » (la carte d'enregistrement ou de suite vient au tour suivant)
5. **brouillon** (`draft`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : mode direct, juste après le rendu : connecteur BarakaSocial disponible et post prêt (ou version révisée ou l'auteur vient de demander l'enregistrement à la suite) : au tour suivant, demander en une carte (outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) : enregistrer ce texte exact en brouillon sans date (dire lequel : texte analysé ou version révisée) ou pas maintenant ; enregistrer seulement après un oui donné depuis cette question (cité avec --answer) : save_post en brouillon sans date, un brouillon existant transmis est mis à jour plutôt que dupliqué ; rapporter l'id du brouillon ; jamais publier ni programmer ; refus : sauter en citant l'auteur ; sauter sans citation, avec la raison dite à l'auteur, seulement quand : pas de connecteur (texte en bloc copiable, rien n'est enregistré), post à renforcer (l'enregistrement reste proposé à la suite), post déjà enregistré et inchangé (mode lecture : donner son id)
6. **image** (`image`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : un brouillon vient d'être enregistré ou mis à jour dans ce flow : toujours demander en une carte (outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), carte directe si rien n'est à lire avant) : trouver une image (linkedin-image-finder en mode routed, flow.py start routed dans son dossier, avec le post et l'id du brouillon pour associer l'image à ce brouillon sans en créer un second ; association seulement après un oui frais sur l'aperçu), pas d'image ou s'arrêter là ; citer la réponse donnée depuis cette question (--answer) ; jamais sauter sans citation après un brouillon enregistré ; Image Finder rend la main ici, puis l'étape suite ; « s'arrêter là » : done en citant puis flow.py stop --reason ; aucun brouillon enregistré dans ce flow (refus, pas de connecteur, post à renforcer, déjà enregistré) : sauter sans citation avec la raison « post non enregistré » ; transmettre sources, crédits, statut des droits et restrictions à Image Finder ; pour les droits inconnus il affiche l'avertissement en gras sur le visuel exact avant transfert et intègre le choix à l'envoi ; confirmation séparée après aperçu
7. **suite** (`next`, obligatoire, 👤 auteur) : une question, 2 à 4 suites, la recommandée en premier, plus « s'arrêter là », seulement celles qui ont du sens : brouillon enregistré : premier commentaire (linkedin-comment-writer en mode routed, avec le post et l'id du brouillon ; recommandé alors) ; prêt mais non enregistré : image (linkedin-image-finder en mode routed), enregistrer quand même (flow.py back draft) ; à renforcer : correction ou reprise (linkedin-post-writer), phrase à emporter (linkedin-takeaway-line en mode routed) si la fin en manque ; mode correct : autre tour de corrections ; réanalyser une version révisée ; outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) ; si un contenu à lire précède, finir le tour sur le contenu et poser la carte au tour suivant ; attendre le choix et le citer (--answer) ; boucles, sans valider cette étape : autre tour de corrections : flow.py back correct ; réanalyser : flow.py back input ; enregistrer : flow.py back draft ; un skill appelé en mode routed rend la main ici : ne pas valider cette étape avant son retour, puis reposer la question avec les suites restantes ; « s'arrêter là » ou linkedin-post-writer : done en citant le choix (puis charger linkedin-post-writer avec le post et les choix faits) ; suites déclarées dans flow.json (choices) : les écrire à la fin du message avec flow.py offer \<ids\> (la recommandée en premier, seulement celles qui ont du sens), puis valider avec flow.py done next --choice \<id ou numéro\> --answer « ses mots » ; go n'est pas un choix (il ouvre la carte) ; un retour déclaré passe par --choice, le script revient lui-même à l'étape ; aucune autre suite ; remember (Retenir une préférence) seulement quand l'auteur a dit une préférence durable ou corrigé la forme d'un texte de ce skill pendant le parcours, jamais écrite ici

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `image` · Image (Image Finder) : passe la main à `linkedin-image-finder` (routed), qui rend la main ici
- `save` · Enregistrer quand même : retour à l'étape `draft`
- `fix` · Correction ou reprise (Post Writer) : passe la main à `linkedin-post-writer`
- `takeaway` · Phrase à emporter (Takeaway Line) : passe la main à `linkedin-takeaway-line` (routed), qui rend la main ici
- `compare` · Comparer à mes meilleurs posts (Post Compare Top) : passe la main à `linkedin-post-compare-top` (routed), qui rend la main ici
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours

## Mode `routed` · analyse appelée par un autre skill (retour à l'appelant) (9 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start routed`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Analyzer · routed" as skill {
        state "👤 1. portée" as s_scope
        state "2. connexion" as s_connect
        state "3. texte" as s_input
        state "4. critères" as s_criteria
        state "5. évaluation" as s_evaluate
        state "6. calcul" as s_preview
        state "7. pourquoi et qui agit" as s_signals
        state "8. rendu" as s_report
        state "9. retour" as s_handback
        [*] --> s_scope
        s_scope --> s_connect
        s_connect --> s_input
        s_input --> s_criteria
        s_criteria --> s_evaluate
        s_evaluate --> s_preview
        s_preview --> s_signals
        s_signals --> s_report
        s_report --> s_handback
        s_handback --> [*]
    }
    [*] --> skill
    skill --> [*]
```

Boucles : aucune.

1. **portée** (`scope`, obligatoire, 👤 auteur) : prendre le mode dans la demande explicite de l'auteur (citée avec --answer) ; mode routed : citer le choix fait chez le skill appelant (enregistré ici avec flow.py author) ; invocation nue : demander analyser seulement (sans enregistrement), analyser et proposer des corrections ici (sans enregistrement) ou enregistrer le diagnostic dans BarakaSocial (pas un post), texte libre permis, avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), carte directe car rien n'est à lire avant ; sans outil natif, une question courte numérotée ; finir le tour et attendre ; jamais d'enregistrement sur silence ou option présélectionnée
2. **connexion** (`connect`, obligatoire) : découvrir les outils BarakaSocial et leurs schémas, résoudre le compte ; compte ambigu : le demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) et attendre ; vérifier get_analysis_criteria et l'outil de calcul (ou get_post_analysis pour lire) ; s'il en manque un, dire ce qui manque, inviter à connecter BarakaSocial et s'arrêter (mode routed : rendre d'abord la main à l'appelant comme à l'étape retour, « pas d'analyse : BarakaSocial manque » ; puis flow.py stop --reason), jamais de score inventé
3. **texte** (`input`, obligatoire) : prendre le dernier texte fourni par l'auteur ou le post choisi via get_post dans ce compte, mots, sauts de ligne et URL intacts, notes internes exclues ; une révision différente du post distant est analysée comme content et signalée, sans écraser le distant ; texte manquant : le demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) et attendre ; entrée invalide : le dire, sans couper ni compléter en silence ; après une boucle, analyser la nouvelle version
4. **critères** (`criteria`, obligatoire) : appeler get_analysis_criteria pour cette analyse ; appliquer sa grille et le schéma de l'outil de calcul, sans grille figée ni champ inventé
5. **évaluation** (`evaluate`, obligatoire) : forces et faiblesse principale avec passages cités (promesse de l'accroche, progression, preuves, clarté, voix, fin selon la forme réelle) ; ne pas exiger d'anecdote pour chaque opinion ; contexte visuel absent signalé ; faits, affirmations, opinions et fiction distingués ; évaluation du client dans le schéma exigé ; plusieurs agents seulement si l'auteur le demande, une seule évaluation réconciliée
6. **calcul** (`preview`, obligatoire) : envoyer le texte exact et l'évaluation à preview_post_analysis ; rapporter seulement le score et les identifiants renvoyés ; en cas d'échec, dire qu'aucun score officiel n'a été obtenu, sans relancer à l'identique ni recalculer pour viser un meilleur score
7. **pourquoi et qui agit** (`signals`, obligatoire) : signaux du client à part du score, jamais envoyés au calcul : pas de pourquoi, pourquoi produit, abstrait sans personne qui agit, conseil au lecteur ; ne pas signaler un calcul d'argent brut, le timing ni un « vous » mis en situation ; citer le passage et donner une direction, sans rien inventer
8. **rendu** (`report`, obligatoire) : dans le message final du tour : version analysée, score réel et provenance, forces, faiblesse principale, suggestions par priorité, avertissements pourquoi et qui agit dans un bloc après le score, lien seulement s'il existe, diagnostic enregistré ou non ; version révisée seule dans un bloc de code si corrections ; mode direct : finir sur « Regardez, puis dites go ou donnez votre choix » (la carte d'enregistrement ou de suite vient au tour suivant)
9. **retour** (`handback`, obligatoire) : mode routed : pas de question de suite ni d'enregistrement ici ; rendre au skill appelant le rapport (score, constats, version révisée s'il y en a) en une ligne de synthèse ; toujours, même après un arrêt ; l'appelant reprend son propre flow là où il en était (enregistrement, image ou sa question de suite)

## Mode `routed_correct` · analyse et corrections appelées par un autre skill (retour à l'appelant) (12 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start routed_correct`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Post Analyzer · routed_correct" as skill {
        state "👤 1. portée" as s_scope
        state "2. connexion" as s_connect
        state "3. texte" as s_input
        state "4. critères" as s_criteria
        state "5. évaluation" as s_evaluate
        state "6. calcul" as s_preview
        state "7. pourquoi et qui agit" as s_signals
        state "8. corrections" as s_correct
        state "9. contrôle" as s_check
        state "10. relecture" as s_review
        state "11. rendu" as s_report
        state "12. retour" as s_handback
        [*] --> s_scope
        s_scope --> s_connect
        s_connect --> s_input
        s_input --> s_criteria
        s_criteria --> s_evaluate
        s_evaluate --> s_preview
        s_preview --> s_signals
        s_signals --> s_correct
        s_correct --> s_check
        s_check --> s_review
        s_review --> s_report
        s_report --> s_handback
        s_handback --> [*]
    }
    [*] --> skill
    skill --> [*]
```

Boucles : aucune.

1. **portée** (`scope`, obligatoire, 👤 auteur) : prendre le mode dans la demande explicite de l'auteur (citée avec --answer) ; mode routed : citer le choix fait chez le skill appelant (enregistré ici avec flow.py author) ; invocation nue : demander analyser seulement (sans enregistrement), analyser et proposer des corrections ici (sans enregistrement) ou enregistrer le diagnostic dans BarakaSocial (pas un post), texte libre permis, avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), carte directe car rien n'est à lire avant ; sans outil natif, une question courte numérotée ; finir le tour et attendre ; jamais d'enregistrement sur silence ou option présélectionnée
2. **connexion** (`connect`, obligatoire) : découvrir les outils BarakaSocial et leurs schémas, résoudre le compte ; compte ambigu : le demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) et attendre ; vérifier get_analysis_criteria et l'outil de calcul (ou get_post_analysis pour lire) ; s'il en manque un, dire ce qui manque, inviter à connecter BarakaSocial et s'arrêter (mode routed : rendre d'abord la main à l'appelant comme à l'étape retour, « pas d'analyse : BarakaSocial manque » ; puis flow.py stop --reason), jamais de score inventé
3. **texte** (`input`, obligatoire) : prendre le dernier texte fourni par l'auteur ou le post choisi via get_post dans ce compte, mots, sauts de ligne et URL intacts, notes internes exclues ; une révision différente du post distant est analysée comme content et signalée, sans écraser le distant ; texte manquant : le demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) et attendre ; entrée invalide : le dire, sans couper ni compléter en silence ; après une boucle, analyser la nouvelle version
4. **critères** (`criteria`, obligatoire) : appeler get_analysis_criteria pour cette analyse ; appliquer sa grille et le schéma de l'outil de calcul, sans grille figée ni champ inventé
5. **évaluation** (`evaluate`, obligatoire) : forces et faiblesse principale avec passages cités (promesse de l'accroche, progression, preuves, clarté, voix, fin selon la forme réelle) ; ne pas exiger d'anecdote pour chaque opinion ; contexte visuel absent signalé ; faits, affirmations, opinions et fiction distingués ; évaluation du client dans le schéma exigé ; plusieurs agents seulement si l'auteur le demande, une seule évaluation réconciliée
6. **calcul** (`preview`, obligatoire) : envoyer le texte exact et l'évaluation à preview_post_analysis ; rapporter seulement le score et les identifiants renvoyés ; en cas d'échec, dire qu'aucun score officiel n'a été obtenu, sans relancer à l'identique ni recalculer pour viser un meilleur score
7. **pourquoi et qui agit** (`signals`, obligatoire) : signaux du client à part du score, jamais envoyés au calcul : pas de pourquoi, pourquoi produit, abstrait sans personne qui agit, conseil au lecteur ; ne pas signaler un calcul d'argent brut, le timing ni un « vous » mis en situation ; citer le passage et donner une direction, sans rien inventer
8. **corrections** (`correct`, obligatoire) : corriger seulement les passages demandés ; passages non précisés : les demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; si un contenu à lire précède, finir le tour sur le contenu et poser la carte au tour suivant) et attendre ; chaque changement lié à un constat ; faits, choix de l'auteur et passages hors périmètre intacts ; version révisée étiquetée à part (le score d'origine ne s'y applique pas) ; jamais d'événement, chiffre, citation ou résultat inventé
9. **contrôle** (`check`, obligatoire) : lancer scripts/check_post.py --hook sur la version révisée (et lint_post si BarakaSocial est connecté) ; corriger tout défaut avant d'afficher
10. **relecture** (`review`, obligatoire) : relecture du contrat (references/reviewer.md) par un sous-agent si possible, en lui passant les lignes écrites ou validées par l'auteur dans la conversation (jamais à changer pour le style ou le ton, seulement un problème factuel), sinon soi-même avec la même liste ; disposition montrer ou corriger
11. **rendu** (`report`, obligatoire) : dans le message final du tour : version analysée, score réel et provenance, forces, faiblesse principale, suggestions par priorité, avertissements pourquoi et qui agit dans un bloc après le score, lien seulement s'il existe, diagnostic enregistré ou non ; version révisée seule dans un bloc de code si corrections ; mode direct : finir sur « Regardez, puis dites go ou donnez votre choix » (la carte d'enregistrement ou de suite vient au tour suivant)
12. **retour** (`handback`, obligatoire) : mode routed : pas de question de suite ni d'enregistrement ici ; rendre au skill appelant le rapport (score, constats, version révisée s'il y en a) en une ligne de synthèse ; toujours, même après un arrêt ; l'appelant reprend son propre flow là où il en était (enregistrement, image ou sa question de suite)
