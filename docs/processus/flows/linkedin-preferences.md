# linkedin-preferences

Workflow verrouillé de `linkedin-preferences` : 2 modes. Page générée par `scripts/build_flow_diagrams.py` depuis `skills/linkedin-preferences/scripts/flow.json` (ne pas la modifier à la main). Le script `scripts/flow.py` du skill refuse une étape tant que les précédentes ne sont pas faites ou sautées et affiche la ligne « Étape n/N ».

Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `direct` · préférences relevées ou gérées à la demande de l'auteur (7 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start direct`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Preferences · direct" as skill {
        state "1. lecture" as s_read
        state "2. relevé" as s_collect
        state "3. contrôle" as s_check
        state "4. proposition" as s_propose
        state "👤 5. décision" as s_decision
        state "6. écriture" as s_write
        state "👤 7. suite" as s_next
        [*] --> s_read
        s_read --> s_collect
        s_collect --> s_check
        s_check --> s_propose
        s_propose --> s_decision
        s_decision --> s_write
        s_write --> s_next
        s_decision --> s_collect : boucle
        s_next --> s_collect : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Post Writer · refine" as k_post_writer
    suite --> k_post_writer : Appliquer au post en cours (Post Writer)
    suite --> skill : Une autre préférence (retour à 2. relevé)
    suite --> [*] : Arrêter ici
```

Boucles : 5. decision vers 2. collect ; 7. next vers 2. collect.

1. **lecture** (`read`, obligatoire) : lire le profil choisi (~/.config/barakasocial/editorial-profile.json par défaut ; absent : normal, il sera créé à l'écriture) : preferences, preferences_refused, voice, avoid ; lire le playbook d'écriture privé (~/.config/barakasocial/writing-playbook.md) en lecture seule, jamais modifié ; profil malformé ou d'un autre auteur : le dire, ne rien écraser, demander s'il faut continuer et attendre ; mode routed : prendre aussi la préférence repérée, son exemple et le skill appelant
2. **relevé** (`collect`, obligatoire) : formuler chaque préférence candidate en une règle courte et applicable telle quelle, à partir des mots de l'auteur (« je préfère », « toujours », « jamais », « arrête de ») ou d'une correction de forme qu'il a faite sur un texte produit par un skill ; pour chacune : action (ajouter, corriger ou retirer une règle déjà là), règle exacte, portée (posts, comments, images, profile ou all), exemple avant → après tiré de la conversation, source (le message ou le post) ; une correction de fait ou de contenu propre à un post n'est pas une préférence ; rien de déduit en silence ; aucune candidate : le dire et flow.py stop --reason (mode routed : rendre d'abord la main) ; mode direct sans phrase précise : relever les corrections de forme de la conversation ; demande de voir ses préférences : les montrer en tableau et demander laquelle corriger, retirer ou ajouter
3. **contrôle** (`check`, obligatoire) : pour chaque candidate : doublon d'une règle déjà dans preferences, voice ou avoid (le dire, ne pas la reproposer telle quelle) ; conflit avec une autre préférence, voice, avoid ou une ligne Confirmed du playbook (citer la ligne et ses taux) ; déjà dans preferences_refused (ne la reproposer que si l'auteur la redemande) ; un conflit n'empêche rien : l'auteur garde la main
4. **proposition** (`propose`, obligatoire) : tableau dans le message final, une ligne par règle : action, règle exacte telle qu'elle sera écrite, portée, exemple avant → après, doublon ou conflit éventuel ; finir sur « Regardez, puis dites go ou donnez votre choix »
5. **décision** (`decision`, obligatoire, 👤 auteur, accord frais) : pour chaque règle, une question dans la même carte avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) : valider, refuser ou préciser (texte libre), jamais un seul « tout valider » ; si un contenu à lire précède, finir le tour sur le contenu et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; citer sa réponse (--answer), donnée après la question ; préciser : flow.py back collect avec ses mots, la règle est réécrite puis remontrée ; tout refusé : refus notés à l'écriture, rien d'autre
6. **écriture** (`write`, obligatoire) : écrire seulement ce que l'auteur a décidé, mot pour mot : règle validée ajoutée à preferences ({rule, scope, example, source, since}), corrigée sur place, ou retirée ; refus ajoutés à preferences_refused ({rule, since}) ; garder tous les autres champs, champs inconnus et l'ordre ; pas de doublon ; relire le fichier pour vérifier et donner son chemin et ce qui a changé ; écriture impossible : dire que rien n'est enregistré et donner la règle à copier ; jamais dans un ZIP ni dans le dépôt
7. **suite** (`next`, obligatoire, 👤 auteur) : mode direct : écrire les suites à la fin du message avec flow.py offer \<ids\> (la recommandée en premier, seulement celles qui ont du sens), puis valider avec flow.py done next --choice \<id ou numéro\> --answer « ses mots » ; go n'est pas un choix (il ouvre la carte) ; apply = linkedin-post-writer en mode refine sur le post en cours, avec la règle (le post n'est modifié qu'après son oui) ; more = flow.py revient au relevé ; aucune autre suite

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `apply` · Appliquer au post en cours (Post Writer) : passe la main à `linkedin-post-writer` (refine)
- `more` · Une autre préférence : retour à l'étape `collect`
- `stop` · Arrêter ici : fin du parcours

## Mode `routed` · préférence repérée par un autre skill (retour à l'appelant) (7 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start routed`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Preferences · routed" as skill {
        state "1. lecture" as s_read
        state "2. relevé" as s_collect
        state "3. contrôle" as s_check
        state "4. proposition" as s_propose
        state "👤 5. décision" as s_decision
        state "6. écriture" as s_write
        state "7. retour" as s_handback
        [*] --> s_read
        s_read --> s_collect
        s_collect --> s_check
        s_check --> s_propose
        s_propose --> s_decision
        s_decision --> s_write
        s_write --> s_handback
        s_decision --> s_collect : boucle
        s_handback --> [*]
    }
    [*] --> skill
    skill --> [*]
```

Boucles : 5. decision vers 2. collect.

1. **lecture** (`read`, obligatoire) : lire le profil choisi (~/.config/barakasocial/editorial-profile.json par défaut ; absent : normal, il sera créé à l'écriture) : preferences, preferences_refused, voice, avoid ; lire le playbook d'écriture privé (~/.config/barakasocial/writing-playbook.md) en lecture seule, jamais modifié ; profil malformé ou d'un autre auteur : le dire, ne rien écraser, demander s'il faut continuer et attendre ; mode routed : prendre aussi la préférence repérée, son exemple et le skill appelant
2. **relevé** (`collect`, obligatoire) : formuler chaque préférence candidate en une règle courte et applicable telle quelle, à partir des mots de l'auteur (« je préfère », « toujours », « jamais », « arrête de ») ou d'une correction de forme qu'il a faite sur un texte produit par un skill ; pour chacune : action (ajouter, corriger ou retirer une règle déjà là), règle exacte, portée (posts, comments, images, profile ou all), exemple avant → après tiré de la conversation, source (le message ou le post) ; une correction de fait ou de contenu propre à un post n'est pas une préférence ; rien de déduit en silence ; aucune candidate : le dire et flow.py stop --reason (mode routed : rendre d'abord la main) ; mode direct sans phrase précise : relever les corrections de forme de la conversation ; demande de voir ses préférences : les montrer en tableau et demander laquelle corriger, retirer ou ajouter
3. **contrôle** (`check`, obligatoire) : pour chaque candidate : doublon d'une règle déjà dans preferences, voice ou avoid (le dire, ne pas la reproposer telle quelle) ; conflit avec une autre préférence, voice, avoid ou une ligne Confirmed du playbook (citer la ligne et ses taux) ; déjà dans preferences_refused (ne la reproposer que si l'auteur la redemande) ; un conflit n'empêche rien : l'auteur garde la main
4. **proposition** (`propose`, obligatoire) : tableau dans le message final, une ligne par règle : action, règle exacte telle qu'elle sera écrite, portée, exemple avant → après, doublon ou conflit éventuel ; finir sur « Regardez, puis dites go ou donnez votre choix »
5. **décision** (`decision`, obligatoire, 👤 auteur, accord frais) : pour chaque règle, une question dans la même carte avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message ; sinon une question courte numérotée) : valider, refuser ou préciser (texte libre), jamais un seul « tout valider » ; si un contenu à lire précède, finir le tour sur le contenu et poser la carte au tour suivant (sauf si l'auteur a déjà répondu) ; citer sa réponse (--answer), donnée après la question ; préciser : flow.py back collect avec ses mots, la règle est réécrite puis remontrée ; tout refusé : refus notés à l'écriture, rien d'autre
6. **écriture** (`write`, obligatoire) : écrire seulement ce que l'auteur a décidé, mot pour mot : règle validée ajoutée à preferences ({rule, scope, example, source, since}), corrigée sur place, ou retirée ; refus ajoutés à preferences_refused ({rule, since}) ; garder tous les autres champs, champs inconnus et l'ordre ; pas de doublon ; relire le fichier pour vérifier et donner son chemin et ce qui a changé ; écriture impossible : dire que rien n'est enregistré et donner la règle à copier ; jamais dans un ZIP ni dans le dépôt
7. **retour** (`handback`, obligatoire) : mode routed : pas de question de suite ici ; rendre à l'appelant ce qui a été écrit, refusé ou laissé ; l'appelant applique les règles validées et repose ses suites restantes
