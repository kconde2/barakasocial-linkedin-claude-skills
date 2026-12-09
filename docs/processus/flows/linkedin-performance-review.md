# linkedin-performance-review

Workflow verrouillé de `linkedin-performance-review` : 1 mode. Page générée par `scripts/build_flow_diagrams.py` depuis `skills/linkedin-performance-review/scripts/flow.json` (ne pas la modifier à la main). Le script `scripts/flow.py` du skill refuse une étape tant que les précédentes ne sont pas faites ou sautées et affiche la ligne « Étape n/N ».

Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `review` · revue de ce qui a marché (8 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start review`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Performance Review · review" as skill {
        state "1. connexion" as s_connect
        state "2. période" as s_scope
        state "3. groupes" as s_groups
        state "4. description" as s_describe
        state "5. comparaison" as s_compare
        state "6. rapport" as s_report
        state "👤 7. mise à jour des playbooks" as s_update
        state "👤 8. suite" as s_next
        [*] --> s_connect
        s_connect --> s_scope
        s_scope --> s_groups
        s_groups --> s_describe
        s_describe --> s_compare
        s_compare --> s_report
        s_report --> s_update
        s_update --> s_next
        s_update --> s_scope : boucle
        s_update --> s_report : boucle
        s_next --> s_scope : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Topic Finder" as k_topic_finder
    suite --> k_topic_finder : Prochain sujet avec les playbooks à jour (Topic Finder)
    state "Post Writer" as k_post_writer
    suite --> k_post_writer : Écrire un post (Post Writer)
    state "Post Writer" as k_post_writer
    suite --> k_post_writer : Reprendre un post faible en nouveau brouillon (Post Writer)
    suite --> skill : Revoir une autre période (retour à 2. période)
    suite --> [*] : Arrêter ici
    class s_update optional
```

Boucles : 7. update vers 2. scope, 6. report ; 8. next vers 2. scope.

1. **connexion** (`connect`, obligatoire) : découvrir les outils BarakaSocial et leurs schémas ; il faut list_posts (vue complète ou get_post pour les textes) et get_post_images ; s'il en manque un ou si l'autorisation échoue, dire ce qui manque et s'arrêter (flow.py stop --reason) ; jamais de statistique inventée ; lecture seule : rien n'est enregistré, modifié, programmé, publié ni supprimé
2. **période** (`scope`, obligatoire) : période de l'auteur, sinon 30 derniers jours (12 à 24 mois pour un premier playbook) ; semaine ou posts nommés comparés au reste de la période ; garder les posts dont les stats ont 7 jours ou plus et dire combien sont exclus ; moins de 3 jours de données ne fonde aucun jugement ; après une boucle, appliquer la nouvelle période demandée
3. **groupes** (`groups`, obligatoire) : impressions divisées par la médiane du trimestre (ou du mois pour une revue courte) ; 15 % du haut et du bas selon ce ratio ou 10 et 10 pour un petit ensemble ; regarder aussi réactions et commentaires
4. **description** (`describe`, obligatoire) : étiqueter chaque post sans regarder son groupe : sujet (plateforme, écriture de posts, produit ou offre de l'auteur), forme (catalogue de linkedin-post-writer ou nom court), ouverture et quelqu'un en face, habitudes du texte, image (style, chute visible ; vue avant d'être décrite, sinon le dire), contexte (autres posts du jour, actualité saturée)
5. **comparaison** (`compare`, obligatoire) : lire d'abord les playbooks existants (écriture et visuel) ; un motif compte s'il est nettement plus fréquent chez les meilleurs que chez les plus faibles, deux pourcentages ; contre-exemples ; ne pas attribuer à l'image ce que le texte, un lien ou le calendrier explique ; tester les règles existantes et signaler celles que les données ne soutiennent pas ; comparer les choix passés du journal visuel (linkedin-image-finder) avec leurs résultats quand il existe ; peu de posts = preuve faible, le dire
6. **rapport** (`report`, obligatoire) : dans le message final du tour : groupes comparés, tableau des motifs avec les deux pourcentages et les id de posts, contre-exemples, règles non soutenues, constats du journal visuel, puis au plus cinq changements par playbook (ajouter une hypothèse, confirmer, abandonner, promouvoir une forme « à tester » en « confirmée », promouvoir une mise en page gagnante dans le playbook visuel) selon les règles de statut ; finir le tour sur « Regardez, puis dites go ou donnez votre choix »
7. **mise à jour des playbooks** (`update`, sautable avec une raison, 👤 auteur, accord frais) : au tour suivant (sauf si l'auteur a déjà choisi), demander lesquels écrire avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), un bloc par playbook (écriture, visuel), plusieurs choix, plus « aucun » ; attendre ; écrire seulement les changements approuvés depuis la question (cités avec --answer) dans les playbooks privés hors skill (~/.config/barakasocial/writing-playbook.md, visual-playbook.md ou chemins choisis), relus d'abord, entrées et dates gardées ; refus : sauter en citant l'auteur ; autre période ou autres propositions : flow.py back scope ou flow.py back report ; rapporter chemins et changements écrits ou que rien n'est enregistré
8. **suite** (`next`, obligatoire, 👤 auteur) : une question, la recommandée en premier, plus « s'arrêter là » : prochain sujet avec les playbooks à jour (linkedin-topic-finder), écrire un post (linkedin-post-writer), reprendre un post faible en nouveau brouillon (linkedin-post-writer, jamais modifier un post publié), revoir une autre période ; outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) ; si un contenu à lire précède, finir le tour sur le contenu et poser la carte au tour suivant ; citer le choix (--answer) ; autre période : flow.py back scope sans valider cette étape ; autre skill ou « s'arrêter là » : done en citant le choix, puis charger le skill choisi ; ce skill n'enregistre jamais de post ; suites déclarées dans flow.json (choices) : les écrire à la fin du message avec flow.py offer \<ids\> (la recommandée en premier, seulement celles qui ont du sens), puis valider avec flow.py done next --choice \<id ou numéro\> --answer « ses mots » ; go n'est pas un choix (il ouvre la carte) ; un retour déclaré passe par --choice, le script revient lui-même à l'étape ; aucune autre suite

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `topic` · Prochain sujet avec les playbooks à jour (Topic Finder) : passe la main à `linkedin-topic-finder`
- `write` · Écrire un post (Post Writer) : passe la main à `linkedin-post-writer`
- `rework` · Reprendre un post faible en nouveau brouillon (Post Writer) : passe la main à `linkedin-post-writer`
- `period` · Revoir une autre période : retour à l'étape `scope`
- `stop` · Arrêter ici : fin du parcours
