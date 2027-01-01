# linkedin-takeaway-line

Workflow verrouillé de `linkedin-takeaway-line` : 2 modes. Page générée par `scripts/build_flow_diagrams.py` depuis `skills/linkedin-takeaway-line/scripts/flow.json` (ne pas la modifier à la main). Le script `scripts/flow.py` du skill refuse une étape tant que les précédentes ne sont pas faites ou sautées et affiche la ligne « Étape n/N ».

Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `full` · phrase à emporter (10 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start full`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Takeaway Line · full" as skill {
        state "1. lecture" as s_read
        state "2. lignes existantes" as s_find
        state "3. verdict" as s_verdict
        state "4. candidates" as s_candidates
        state "5. contrôle" as s_check
        state "6. relecture" as s_review
        state "👤 7. choix" as s_choice
        state "👤 8. enregistrement" as s_save
        state "👤 9. image" as s_image
        state "👤 10. suite" as s_next
        [*] --> s_read
        s_read --> s_find
        s_find --> s_verdict
        s_verdict --> s_candidates
        s_candidates --> s_check
        s_check --> s_review
        s_review --> s_choice
        s_choice --> s_save
        s_save --> s_image
        s_image --> s_next
        s_choice --> s_candidates : boucle
        s_save --> s_choice : boucle
        s_save --> s_candidates : boucle
        s_image --> s_choice : boucle
        s_image --> s_candidates : boucle
        s_next --> s_choice : boucle
        s_next --> s_candidates : boucle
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
    state "Post Writer" as k_post_writer
    suite --> k_post_writer : Reprendre le post (Post Writer)
    suite --> skill : Choisir une autre phrase (retour à 7. choix)
    state "Preferences · routed" as k_preferences
    suite --> k_preferences : Retenir une préférence (Préférences)
    k_preferences --> suite : retour
    suite --> [*] : Arrêter ici
    class s_save optional
```

Boucles : 7. choice vers 4. candidates ; 8. save vers 7. choice, 4. candidates ; 9. image vers 7. choice, 4. candidates ; 10. next vers 7. choice, 4. candidates.

1. **lecture** (`read`, obligatoire) : lire tout le post fini (fourni, venu de linkedin-post-writer ou d'un autre skill appelant ou lu dans BarakaSocial sur demande avec un outil de lecture autorisé) ; ne pas demander de brief ; sans post, le dire, proposer linkedin-post-writer et arrêter (mode routed : rendre d'abord la main à l'appelant comme à l'étape retour, « pas de post » ; puis flow.py stop --reason) ; lire le playbook d'écriture privé s'il existe (lignes sur phrases à emporter, formules, chutes, contrastes)
2. **lignes existantes** (`find`, obligatoire) : citer mot pour mot les lignes qui marchent déjà hors contexte, avec leur position (milieu, fin) ; l'ouverture seule ne compte pas
3. **verdict** (`verdict`, obligatoire) : un seul verdict avec sa raison en une phrase : déjà là (la citer), peut en gagner une, n'en a pas besoin, sujet trop faible (dire ce qui manque) ; dire en une ligne si chaque règle du playbook est confirmée, à tester ou abandonnée et la laisser peser ; « n'en a pas besoin », « sujet trop faible » ou « déjà là » sans reformulation : le dire, proposer la suite (linkedin-post-writer recommandé si sujet trop faible ou linkedin-post-analyzer) et arrêter (flow.py stop --reason) ; mode routed : rendre d'abord ce verdict à l'appelant comme à l'étape retour (il reprend son flow et pose sa suite), puis arrêter ; sauf si l'auteur insiste pour des candidates
4. **candidates** (`candidates`, obligatoire) : selon le verdict : peut en gagner une (ou l'auteur insiste) : 3 lignes par défaut ou le nombre demandé ; déjà là : seulement une reformulation plus nette de la même ligne ; sujet trop faible et l'auteur insiste : lignes étiquetées « ne règle pas le sujet » ; bâties seulement sur la matière du post (faits, chiffres, mots, scène), procédés variés (par défaut contraste d'abord s'il y a une vraie opposition, sauf si le playbook confirme un autre procédé), procédés confirmés du playbook préférés ; pour chacune : la ligne, son procédé, où elle va (ligne suivie ou remplacée, citée), le post modifié d'une seule ligne seul dans un bloc copiable ; jamais une ligne déjà refusée ; matière manquante et web disponible : proposer une recherche, chaque fait externe avec source et date, marqué externe, enregistré avec flow.py source et utilisé seulement si l'auteur le choisit
5. **contrôle** (`check`, obligatoire) : lancer scripts/check_post.py sur chaque post modifié (et lint_post si BarakaSocial est connecté) ; corriger tout défaut avant d'afficher
6. **relecture** (`review`, obligatoire) : relecture du contrat (references/reviewer.md) par un sous-agent si possible, en lui passant les lignes écrites ou validées par l'auteur dans la conversation (jamais à changer pour le style ou le ton, seulement un problème factuel), sinon soi-même avec la même liste ; disposition montrer ou corriger
7. **choix** (`choice`, obligatoire, 👤 auteur) : afficher les candidates dans le message final du tour et le finir sur « Regardez, puis dites go ou donnez votre choix » ; au tour suivant (sauf si l'auteur a déjà choisi), demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) : en choisir une (recommandée d'abord), en modifier une, d'autres, aucune ; attendre et citer avec --answer ; une option présélectionnée ou le silence n'est pas un choix ; « modifier » ou « d'autres » : flow.py back candidates ; une ou deux lignes au plus (deux seulement sur demande explicite), jamais réécrire le post
8. **enregistrement** (`save`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : connecteur BarakaSocial disponible : demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; si un contenu à lire précède, finir le tour sur le contenu et poser la carte au tour suivant) d'enregistrer ce post exact (avec la ligne choisie) en brouillon sans date ; enregistrer seulement après un oui donné depuis la question (cité avec --answer), un brouillon existant transmis est mis à jour plutôt que dupliqué ; rapporter l'id ; refus : sauter en citant l'auteur ; sans connecteur : sauter sans citation, donner le post en bloc copiable et dire que rien n'est enregistré ; jamais publier ni programmer
9. **image** (`image`, obligatoire, 👤 auteur, accord frais) : Conservation du visuel courant explicitement demandée dans la réponse à l'enregistrement : done image --keep sans intervention sur les médias. Sinon : mode direct seulement (en mode routed, jamais : l'appelant le fait), toujours après l'enregistrement (ou son refus) : demander en une carte : trouver une image (linkedin-image-finder en mode routed, flow.py start routed dans son dossier, en lui passant le post avec la ligne choisie et l'id du brouillon pour associer l'image à ce brouillon sans en créer un second ; association seulement après un oui frais sur l'aperçu), pas d'image ou s'arrêter là ; avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) ; carte directe si rien n'est à lire avant ; proposer une fois que la ligne choisie porte aussi le texte de l'image (courte, lisible, tient sans le post) ; ne pas créer l'image ici ; citer la réponse donnée depuis cette question (--answer) ; Image Finder rend la main ici, puis l'étape suite ; « s'arrêter là » : done en citant puis flow.py stop --reason ; changer la ligne avant l'image : flow.py back choice ou candidates ; transmettre sources, crédits, statut des droits et restrictions à Image Finder ; pour les droits inconnus il affiche l'avertissement en gras sur le visuel exact avant transfert et intègre le choix à l'envoi ; confirmation séparée après aperçu
10. **suite** (`next`, obligatoire, 👤 auteur) : toujours après l'image (et après le retour de linkedin-image-finder s'il a été lancé) : une question, 2 à 4 suites, la recommandée en premier, plus « s'arrêter là » : premier commentaire (linkedin-comment-writer en mode routed, avec le post et l'id du brouillon) si le post est enregistré (recommandé alors), analyse officielle (linkedin-post-analyzer en mode routed), reprendre le post (linkedin-post-writer) si le verdict l'exige ; outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), carte directe si rien n'est à lire avant ; citer le choix (--answer) ; un skill appelé en mode routed rend la main ici : ne pas valider cette étape avant son retour, puis reposer la question avec les suites restantes ; « s'arrêter là » ou linkedin-post-writer : done en citant le choix ; changer la ligne : flow.py back choice ou candidates sans valider cette étape, puis nouvel enregistrement (mise à jour du brouillon) avec un oui frais ; suites déclarées dans flow.json (choices) : les écrire à la fin du message avec flow.py offer \<ids\> (la recommandée en premier, seulement celles qui ont du sens), puis valider avec flow.py done next --choice \<id ou numéro\> --answer « ses mots » ; go n'est pas un choix (il ouvre la carte) ; un retour déclaré passe par --choice, le script revient lui-même à l'étape ; aucune autre suite ; remember (Retenir une préférence) seulement quand l'auteur a dit une préférence durable ou corrigé la forme d'un texte de ce skill pendant le parcours, jamais écrite ici

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (routed), qui rend la main ici
- `analyze` · Analyse officielle (Post Analyzer) : passe la main à `linkedin-post-analyzer` (routed), qui rend la main ici
- `rework` · Reprendre le post (Post Writer) : passe la main à `linkedin-post-writer`
- `other` · Choisir une autre phrase : retour à l'étape `choice`
- `remember` · Retenir une préférence (Préférences) : passe la main à `linkedin-preferences` (routed), qui rend la main ici
- `stop` · Arrêter ici : fin du parcours

## Mode `routed` · phrase à emporter appelée par un autre skill (retour à l'appelant) (8 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start routed`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Takeaway Line · routed" as skill {
        state "1. lecture" as s_read
        state "2. lignes existantes" as s_find
        state "3. verdict" as s_verdict
        state "4. candidates" as s_candidates
        state "5. contrôle" as s_check
        state "6. relecture" as s_review
        state "👤 7. choix" as s_choice
        state "8. retour" as s_handback
        [*] --> s_read
        s_read --> s_find
        s_find --> s_verdict
        s_verdict --> s_candidates
        s_candidates --> s_check
        s_check --> s_review
        s_review --> s_choice
        s_choice --> s_handback
        s_choice --> s_candidates : boucle
        s_handback --> [*]
    }
    [*] --> skill
    skill --> [*]
```

Boucles : 7. choice vers 4. candidates.

1. **lecture** (`read`, obligatoire) : lire tout le post fini (fourni, venu de linkedin-post-writer ou d'un autre skill appelant ou lu dans BarakaSocial sur demande avec un outil de lecture autorisé) ; ne pas demander de brief ; sans post, le dire, proposer linkedin-post-writer et arrêter (mode routed : rendre d'abord la main à l'appelant comme à l'étape retour, « pas de post » ; puis flow.py stop --reason) ; lire le playbook d'écriture privé s'il existe (lignes sur phrases à emporter, formules, chutes, contrastes)
2. **lignes existantes** (`find`, obligatoire) : citer mot pour mot les lignes qui marchent déjà hors contexte, avec leur position (milieu, fin) ; l'ouverture seule ne compte pas
3. **verdict** (`verdict`, obligatoire) : un seul verdict avec sa raison en une phrase : déjà là (la citer), peut en gagner une, n'en a pas besoin, sujet trop faible (dire ce qui manque) ; dire en une ligne si chaque règle du playbook est confirmée, à tester ou abandonnée et la laisser peser ; « n'en a pas besoin », « sujet trop faible » ou « déjà là » sans reformulation : le dire, proposer la suite (linkedin-post-writer recommandé si sujet trop faible ou linkedin-post-analyzer) et arrêter (flow.py stop --reason) ; mode routed : rendre d'abord ce verdict à l'appelant comme à l'étape retour (il reprend son flow et pose sa suite), puis arrêter ; sauf si l'auteur insiste pour des candidates
4. **candidates** (`candidates`, obligatoire) : selon le verdict : peut en gagner une (ou l'auteur insiste) : 3 lignes par défaut ou le nombre demandé ; déjà là : seulement une reformulation plus nette de la même ligne ; sujet trop faible et l'auteur insiste : lignes étiquetées « ne règle pas le sujet » ; bâties seulement sur la matière du post (faits, chiffres, mots, scène), procédés variés (par défaut contraste d'abord s'il y a une vraie opposition, sauf si le playbook confirme un autre procédé), procédés confirmés du playbook préférés ; pour chacune : la ligne, son procédé, où elle va (ligne suivie ou remplacée, citée), le post modifié d'une seule ligne seul dans un bloc copiable ; jamais une ligne déjà refusée ; matière manquante et web disponible : proposer une recherche, chaque fait externe avec source et date, marqué externe, enregistré avec flow.py source et utilisé seulement si l'auteur le choisit
5. **contrôle** (`check`, obligatoire) : lancer scripts/check_post.py sur chaque post modifié (et lint_post si BarakaSocial est connecté) ; corriger tout défaut avant d'afficher
6. **relecture** (`review`, obligatoire) : relecture du contrat (references/reviewer.md) par un sous-agent si possible, en lui passant les lignes écrites ou validées par l'auteur dans la conversation (jamais à changer pour le style ou le ton, seulement un problème factuel), sinon soi-même avec la même liste ; disposition montrer ou corriger
7. **choix** (`choice`, obligatoire, 👤 auteur) : afficher les candidates dans le message final du tour et le finir sur « Regardez, puis dites go ou donnez votre choix » ; au tour suivant (sauf si l'auteur a déjà choisi), demander avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) : en choisir une (recommandée d'abord), en modifier une, d'autres, aucune ; attendre et citer avec --answer ; une option présélectionnée ou le silence n'est pas un choix ; « modifier » ou « d'autres » : flow.py back candidates ; une ou deux lignes au plus (deux seulement sur demande explicite), jamais réécrire le post
8. **retour** (`handback`, obligatoire) : mode routed : pas d'enregistrement, d'image ni de question de suite ici ; rendre au skill appelant le post avec la ligne choisie (ou « aucune ») et sa position ; l'appelant reprend son propre flow et pose enregistrement, puis image, puis suite
