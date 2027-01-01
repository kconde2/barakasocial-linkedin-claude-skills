# linkedin-hook-generator

Workflow verrouillé de `linkedin-hook-generator` : 1 mode. Page générée par `scripts/build_flow_diagrams.py` depuis `skills/linkedin-hook-generator/scripts/flow.json` (ne pas la modifier à la main). Le script `scripts/flow.py` du skill refuse une étape tant que les précédentes ne sont pas faites ou sautées et affiche la ligne « Étape n/N ».

Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `full` · accroches (14 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start full`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Hook Generator · full" as skill {
        state "1. lecture" as s_read
        state "2. force du post" as s_strength
        state "👤 3. post faible" as s_weak
        state "👤 4. réglages" as s_settings
        state "5. génération" as s_generate
        state "6. contrôle" as s_check
        state "7. relecture" as s_review
        state "👤 8. choix" as s_choice
        state "👤 9. utilisation" as s_use
        state "10. greffe" as s_graft
        state "👤 11. validation" as s_graft_ok
        state "👤 12. enregistrement" as s_save
        state "👤 13. image" as s_image
        state "👤 14. suite" as s_next
        [*] --> s_read
        s_read --> s_strength
        s_strength --> s_weak
        s_weak --> s_settings
        s_settings --> s_generate
        s_generate --> s_check
        s_check --> s_review
        s_review --> s_choice
        s_choice --> s_use
        s_use --> s_graft
        s_graft --> s_graft_ok
        s_graft_ok --> s_save
        s_save --> s_image
        s_image --> s_next
        s_choice --> s_settings : boucle
        s_choice --> s_generate : boucle
        s_use --> s_choice : boucle
        s_graft_ok --> s_choice : boucle
        s_graft_ok --> s_graft : boucle
        s_save --> s_choice : boucle
        s_save --> s_graft : boucle
        s_image --> s_choice : boucle
        s_image --> s_graft : boucle
        s_next --> s_choice : boucle
        s_next --> s_graft : boucle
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
    suite --> skill : D'autres accroches (retour à 8. choix)
    suite --> skill : Changer l'accroche greffée (retour à 10. greffe)
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_weak,s_save,s_image optional
```

Boucles : 8. choice vers 4. settings, 5. generate ; 9. use vers 8. choice ; 11. graft_ok vers 8. choice, 10. graft ; 12. save vers 8. choice, 10. graft ; 13. image vers 8. choice, 10. graft ; 14. next vers 8. choice, 10. graft.

1. **lecture** (`read`, obligatoire) : lire le post fini (collé ou lu dans BarakaSocial par son id avec un outil de lecture autorisé) ; des notes ou un sujet seul : le dire, pas de greffe possible ensuite et proposer linkedin-post-writer si l'auteur veut un post entier ; lire le playbook d'écriture privé s'il existe (sections accroches, pourquoi, temps, mise en forme) ; relever l'idée centrale, le public, l'enjeu, le fait le plus fort (scène, quelqu'un en face, chiffre) et ce que la suite du post délivre ; citer mot pour mot l'accroche actuelle
2. **force du post** (`strength`, obligatoire) : un verdict en une phrase avec sa raison : fort (il y a un fait, une tension ou un enjeu que la suite délivre) ou faible (pas de fait, pas de tension, pas d'enjeu ou une suite qui ne tient pas la promesse) ; juger l'accroche actuelle : la garder est une option si elle est forte, avec une raison concrète ; dire en une ligne si chaque règle du playbook sur les accroches est confirmée, à tester ou abandonnée
3. **post faible** (`weak`, sautable avec une raison, 👤 auteur, sautable sans citation si la condition est remplie) : post faible seulement : le dire clairement, sans écrire d'accroches et proposer 2 ou 3 angles plus forts tirés de la matière du post (jamais inventés) ; demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) : partir d'un angle (recommandé d'abord), retravailler le post (linkedin-post-writer : flow.py stop --reason puis le lancer avec le post), s'arrêter là (flow.py stop --reason) ; citer la réponse (--answer) ; post fort : flow.py skip weak --reason « post assez fort » et le dire
4. **réglages** (`settings`, obligatoire, 👤 auteur) : toujours demander, sauf si la demande le dit déjà (la citer) : une seule carte avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) avec un bloc par décision : combien d'accroches (3, 5 ou 10) ; types mélangés (recommandé) ou un type précis (scène vécue, contre-pied, défaillance, curiosité, enjeu, chiffre, promesse chiffrée à tester) ; citer la réponse (--answer)
5. **génération** (`generate`, obligatoire) : écrire le nombre choisi, réparti entre les types demandés et présents dans la matière (jamais forcer un type, jamais inventer un fait, une citation, une émotion ou un drame) ; par défaut (à tester), scène vécue avec quelqu'un en face, racontée au passé, en premier quand le post en contient une, sauf si le playbook de l'auteur classe les types autrement ; défaillance ou drame d'autrui seulement depuis une vraie source (flow.py source) ou le vécu de l'auteur ; en types mélangés, environ une fois sur cinq une promesse chiffrée marquée « à tester » (combien + quoi + qui + ressenti + promesse, par exemple « 3 erreurs qui coûtent leurs missions aux freelances ») seulement si le post délivre bien cette liste ; par défaut, un contre-pied seul ou une affirmation plate est marqué « risqué », sauf si le playbook de l'auteur confirme ces types ; pas de limite de mots imposée : elle doit se comprendre en une seconde ; chiffres en chiffres ; la promesse doit être tenue par la suite du post
6. **contrôle** (`check`, obligatoire) : pour chaque accroche : comprise en une seconde ; qui (le lecteur visé se reconnaît ou quelqu'un est en face) ; promesse (ce qu'on gagne à lire la suite) tenue par la suite ; spécifique au post ; tension ou enjeu présent ; retirer ou réécrire celles qui échouent ; lancer scripts/check_post.py sur chaque accroche (et lint_post si BarakaSocial est connecté) ; corriger tout défaut avant d'afficher
7. **relecture** (`review`, obligatoire) : relecture du contrat (references/reviewer.md) par un sous-agent si possible, en lui passant les lignes écrites ou validées par l'auteur dans la conversation (jamais à changer pour le style ou le ton, seulement un problème factuel), sinon soi-même avec la même liste ; disposition montrer ou corriger
8. **choix** (`choice`, obligatoire, 👤 auteur) : afficher dans le message final du tour un tableau (accroche, type, pourquoi lire la suite, risque de promesse non tenue), le top 3 d'abord et une recommandation en une phrase ; l'accroche actuelle peut être une option, étiquetée ; chaque accroche aussi dans un bloc de code copiable ; finir sur « Regardez, puis dites go ou donnez votre choix » ; au tour suivant (sauf si l'auteur a déjà choisi), demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) : une accroche (recommandée d'abord), d'autres, un autre type, aucune ; citer avec --answer ; « d'autres » : flow.py back generate ; « un autre type » ou un autre nombre : flow.py back settings ; « aucune » : flow.py stop --reason
9. **utilisation** (`use`, obligatoire, 👤 auteur) : demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) comment utiliser l'accroche choisie : remplacer seulement le début du post (recommandé quand un post fini est là), réécrire le post depuis cette accroche (linkedin-post-writer en mode refine : flow.py stop --reason puis le lancer avec le post et l'accroche), juste la copier (flow.py stop --reason « copie seule ») ; sans post fini, seulement copier ou écrire le post (linkedin-post-writer) ; citer la réponse (--answer) ; changer d'accroche : flow.py back choice
10. **greffe** (`graft`, obligatoire) : remplacer seulement l'accroche, ajuster si besoin la transition vers la suite (une ou deux lignes, signalées), le reste du post intact mot pour mot ; respecter la mise en forme de l'auteur ; lancer scripts/check_post.py sur le post entier puis la relecture ; afficher le post complet dans un bloc de code dans le message final et finir sur « Regardez, puis dites go ou donnez votre choix »
11. **validation** (`graft_ok`, obligatoire, 👤 auteur) : au tour suivant, demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) : il me va (recommandé), ajuster (flow.py back graft), une autre accroche (flow.py back choice) ; citer la réponse (--answer)
12. **enregistrement** (`save`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : connecteur BarakaSocial disponible : demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) d'enregistrer ce post exact en brouillon sans date (un brouillon existant, venu de l'id lu au départ, est mis à jour plutôt que dupliqué) ; enregistrer seulement après un oui donné depuis la question (cité avec --answer) ; rapporter l'id ; refus : sauter en citant l'auteur ; sans connecteur : sauter sans citation, donner le post en bloc copiable et dire que rien n'est enregistré ; jamais publier ni programmer
13. **image** (`image`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : Conservation du visuel courant explicitement demandée dans la réponse à l'enregistrement : done image --keep sans intervention sur les médias. Sinon : toujours après l'enregistrement (ou son refus) : demander en une carte avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) : trouver une image (linkedin-image-finder en mode routed, flow.py start routed dans son dossier, avec le post et l'id du brouillon pour associer l'image à ce brouillon sans en créer un second ; association seulement après un oui frais sur l'aperçu), pas d'image, s'arrêter là ; citer la réponse donnée depuis cette question (--answer) ; sauter sans citation seulement quand aucun brouillon n'a été enregistré, avec la raison « post non enregistré » ; Image Finder rend la main ici, puis l'étape suite ; « s'arrêter là » : done en citant puis flow.py stop --reason ; transmettre sources, crédits, statut des droits et restrictions à Image Finder ; pour les droits inconnus il affiche l'avertissement en gras sur le visuel exact avant transfert et intègre le choix à l'envoi ; confirmation séparée après aperçu
14. **suite** (`next`, obligatoire, 👤 auteur) : une question avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), 2 à 4 suites, la recommandée en premier, plus « s'arrêter là » : premier commentaire (linkedin-comment-writer en mode routed, avec le post et l'id du brouillon) si le post est enregistré (recommandé alors), analyse officielle (linkedin-post-analyzer en mode routed), d'autres accroches ; citer le choix (--answer) ; un skill appelé en mode routed rend la main ici : ne pas valider cette étape avant son retour, puis reposer la question avec les suites restantes ; « s'arrêter là » : done en citant le choix ; changer l'accroche : flow.py back choice ou graft sans valider cette étape, puis nouvel enregistrement (mise à jour du brouillon) avec un oui frais ; suites déclarées dans flow.json (choices) : les écrire à la fin du message avec flow.py offer \<ids\> (la recommandée en premier, seulement celles qui ont du sens), puis valider avec flow.py done next --choice \<id ou numéro\> --answer « ses mots » ; go n'est pas un choix (il ouvre la carte) ; un retour déclaré passe par --choice, le script revient lui-même à l'étape ; aucune autre suite ; remember (Retenir une préférence) seulement quand l'auteur a dit une préférence durable ou corrigé la forme d'un texte de ce skill pendant le parcours, jamais écrite ici

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `analyze` · Analyse officielle (Post Analyzer) : passe la main à `linkedin-post-analyzer` (routed), qui rend la main ici
- `other` · D'autres accroches : retour à l'étape `choice`
- `graft` · Changer l'accroche greffée : retour à l'étape `graft`
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours
