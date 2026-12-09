# linkedin-onboarding

Workflow verrouillé de `linkedin-onboarding` : 2 modes. Page générée par `scripts/build_flow_diagrams.py` depuis `skills/linkedin-onboarding/scripts/flow.json` (ne pas la modifier à la main). Le script `scripts/flow.py` du skill refuse une étape tant que les précédentes ne sont pas faites ou sautées et affiche la ligne « Étape n/N ».

Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `full` · onboarding complet (10 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start full`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Onboarding · full" as skill {
        state "1. état" as s_status
        state "👤 2. objectifs" as s_objectives
        state "👤 3. section" as s_choose
        state "👤 4. accord de lecture" as s_consent_read
        state "5. pré-remplissage" as s_prefill
        state "👤 6. questions" as s_questions
        state "7. aperçu" as s_preview
        state "👤 8. écriture" as s_write
        state "9. compte rendu" as s_report
        state "👤 10. suite" as s_next
        [*] --> s_status
        s_status --> s_objectives
        s_objectives --> s_choose
        s_choose --> s_consent_read
        s_consent_read --> s_prefill
        s_prefill --> s_questions
        s_questions --> s_preview
        s_preview --> s_write
        s_write --> s_report
        s_report --> s_next
        s_write --> s_questions : boucle
        s_write --> s_preview : boucle
        s_next --> s_choose : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    suite --> skill : Une autre section manquante (retour à 3. section)
    state "Topic Finder" as k_topic_finder
    suite --> k_topic_finder : Trouver un sujet (Topic Finder)
    state "Post Writer" as k_post_writer
    suite --> k_post_writer : Écrire un post (Post Writer)
    suite --> [*] : Arrêter ici
    class s_objectives,s_consent_read,s_write optional
```

Boucles : 8. write vers 6. questions, 7. preview ; 10. next vers 3. choose.

1. **état** (`status`, obligatoire) : lire le profil choisi (~/.config/barakasocial/editorial-profile.json par défaut ; fichier absent normal) ; malformé ou d'un autre auteur : le dire, ne rien écraser, demander s'il faut continuer avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) et attendre ; refus : flow.py stop --reason ; vérifier chaque section sur ses champs (onboarding.sections et minimum du schéma) ; tableau court dans le message final : section, statut (faite, partielle avec ce qui manque, passée, pas commencée), skills qui l'utilisent ; finir sur « Regardez, puis dites go ou donnez votre choix » quand une question suit
2. **objectifs** (`objectives`, sautable avec une raison, 👤 auteur, sautable sans citation si la condition est remplie) : si editorial.objectives est vide : demander les objectifs (être découvert, créer la confiance, démontrer l'expertise, générer des opportunités ; plusieurs choix, texte libre) en une question avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) ; si un contenu à lire précède (tableau d'état), finir le tour sur le contenu et poser la carte au tour suivant ; attendre et citer avec --answer ; objectifs déjà renseignés : sauter sans citation avec cette raison
3. **section** (`choose`, obligatoire, 👤 auteur) : proposer les sections à remplir en une question, la recommandée en premier (première section manquante ou partielle exigée par l'objectif principal, ordre who_i_am, target, proof, offer, references ; une section passée seulement si l'auteur la demande ou si l'objectif l'exige), plus « s'arrêter là » ; outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) ; si un contenu à lire précède, finir le tour sur le contenu et poser la carte au tour suivant ; attendre le choix (cité avec --answer) ; « s'arrêter là » : flow.py stop --reason
4. **accord de lecture** (`consent_read`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : seulement si un connecteur BarakaSocial autorisé est là et que la section gagnerait au profil LinkedIn ou aux posts publiés : demander l'accord pour lire (outils de lecture seuls) avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), carte directe si rien n'est à lire avant ; attendre un oui donné depuis la question (cité avec --answer) ; refus : sauter en citant l'auteur ; pas de connecteur ou lecture inutile : sauter sans citation avec la raison
5. **pré-remplissage** (`prefill`, obligatoire) : rassembler sans demander : champs du profil, conversation, playbooks privés ~/.config/barakasocial/\*-playbook.md (lecture seule, jamais copiés dans le profil) ; profil LinkedIn et posts publiés seulement si l'accord de lecture est donné ; chaque proposition marquée inferred avec sa source (ex. « post publié du 2026-03-02 »), rien d'inventé
6. **questions** (`questions`, obligatoire, 👤 auteur) : la raison de la section en une ligne dans l'intitulé de la carte, puis 3 questions au plus (tableau du SKILL), un bloc par question, propositions pré-remplies (inferred) en premier, texte libre accepté ; sauter une question déjà validée dans le profil ; outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), sinon questions numérotées dans un seul message ; finir le tour et attendre les réponses (citées avec --answer) ; preuve sans source : demander d'où elle vient ou la mettre dans missing ; « passer » : la section sera enregistrée skipped (aperçu puis accord)
7. **aperçu** (`preview`, obligatoire) : afficher dans le message final le tableau champ, valeur, base (reported ou inferred), source et le statut qui serait enregistré (done si le minimum est atteint, sinon partial avec missing ou skipped) ; finir le tour sur « Regardez, puis dites go ou donnez votre choix (écrire, modifier, ne pas écrire) » ; la carte écrire, modifier, ne pas écrire vient au tour suivant si l'auteur n'a pas déjà répondu
8. **écriture** (`write`, sautable avec une raison, 👤 auteur, accord frais) : écrire seulement après un accord explicite donné depuis l'aperçu (cité avec --answer) : relire le fichier, fusionner sans supprimer, garder les ID, sans doublon, onboarding.sections.\<key\> (statut, updated_at, missing) dans la même écriture, vérifier le JSON enregistré ; « modifier » : flow.py back questions (changer des réponses) ou flow.py back preview (corriger l'aperçu) ; « ne pas écrire » : sauter en citant l'auteur ; silence, option présélectionnée ou choix antérieur n'est pas un accord
9. **compte rendu** (`report`, obligatoire) : donner le chemin et ce qui a vraiment été enregistré, dont ce qui reste inferred ; rien écrit : le dire ; sans accès fichier, donner le JSON à copier et dire que rien n'est enregistré
10. **suite** (`next`, obligatoire, 👤 auteur) : une question, la recommandée en premier, plus « s'arrêter là » : autre section manquante (celle que l'objectif exige d'abord), trouver un sujet (linkedin-topic-finder), écrire un post (linkedin-post-writer) ; outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message) ; si un contenu à lire précède, finir le tour sur le contenu et poser la carte au tour suivant ; citer le choix (--answer) ; une autre section : flow.py back choose sans valider cette étape ; autre skill ou « s'arrêter là » : done en citant le choix, puis charger le skill choisi ; suites déclarées dans flow.json (choices) : les écrire à la fin du message avec flow.py offer \<ids\> (la recommandée en premier, seulement celles qui ont du sens), puis valider avec flow.py done next --choice \<id ou numéro\> --answer « ses mots » ; go n'est pas un choix (il ouvre la carte) ; un retour déclaré passe par --choice, le script revient lui-même à l'étape ; aucune autre suite

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `section` · Une autre section manquante : retour à l'étape `choose`
- `topic` · Trouver un sujet (Topic Finder) : passe la main à `linkedin-topic-finder`
- `write` · Écrire un post (Post Writer) : passe la main à `linkedin-post-writer`
- `stop` · Arrêter ici : fin du parcours

## Mode `jit` · juste à temps (une section) (8 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start jit`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Onboarding · jit" as skill {
        state "1. section demandée" as s_section
        state "👤 2. accord de lecture" as s_consent_read
        state "3. pré-remplissage" as s_prefill
        state "👤 4. questions" as s_questions
        state "5. aperçu" as s_preview
        state "👤 6. écriture" as s_write
        state "7. compte rendu" as s_report
        state "8. retour" as s_handback
        [*] --> s_section
        s_section --> s_consent_read
        s_consent_read --> s_prefill
        s_prefill --> s_questions
        s_questions --> s_preview
        s_preview --> s_write
        s_write --> s_report
        s_report --> s_handback
        s_write --> s_questions : boucle
        s_write --> s_preview : boucle
        s_handback --> [*]
    }
    [*] --> skill
    skill --> [*]
    class s_consent_read,s_write optional
```

Boucles : 6. write vers 4. questions, 5. preview.

1. **section demandée** (`section`, obligatoire) : prendre la seule section demandée par le skill appelant (qui garde son propre flow et son id) ; pas de menu, pas d'autre section, pas de question de suite
2. **accord de lecture** (`consent_read`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : seulement si un connecteur BarakaSocial autorisé est là et que la section gagnerait au profil LinkedIn ou aux posts publiés : demander l'accord pour lire (outils de lecture seuls) avec l'outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), carte directe si rien n'est à lire avant ; attendre un oui donné depuis la question (cité avec --answer) ; refus : sauter en citant l'auteur ; pas de connecteur ou lecture inutile : sauter sans citation avec la raison
3. **pré-remplissage** (`prefill`, obligatoire) : rassembler sans demander : champs du profil, conversation, playbooks privés ~/.config/barakasocial/\*-playbook.md (lecture seule, jamais copiés dans le profil) ; profil LinkedIn et posts publiés seulement si l'accord de lecture est donné ; chaque proposition marquée inferred avec sa source (ex. « post publié du 2026-03-02 »), rien d'inventé
4. **questions** (`questions`, obligatoire, 👤 auteur) : la raison de la section en une ligne dans l'intitulé de la carte, puis 3 questions au plus (tableau du SKILL), un bloc par question, propositions pré-remplies (inferred) en premier, texte libre accepté ; sauter une question déjà validée dans le profil ; outil de question natif (clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible (il attend la réponse ; ne pas le croire absent parce que la session est en mode Default), sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message), sinon questions numérotées dans un seul message ; finir le tour et attendre les réponses (citées avec --answer) ; preuve sans source : demander d'où elle vient ou la mettre dans missing ; « passer » : la section sera enregistrée skipped (aperçu puis accord)
5. **aperçu** (`preview`, obligatoire) : afficher dans le message final le tableau champ, valeur, base (reported ou inferred), source et le statut qui serait enregistré (done si le minimum est atteint, sinon partial avec missing ou skipped) ; finir le tour sur « Regardez, puis dites go ou donnez votre choix (écrire, modifier, ne pas écrire) » ; la carte écrire, modifier, ne pas écrire vient au tour suivant si l'auteur n'a pas déjà répondu
6. **écriture** (`write`, sautable avec une raison, 👤 auteur, accord frais) : écrire seulement après un accord explicite donné depuis l'aperçu (cité avec --answer) : relire le fichier, fusionner sans supprimer, garder les ID, sans doublon, onboarding.sections.\<key\> (statut, updated_at, missing) dans la même écriture, vérifier le JSON enregistré ; « modifier » : flow.py back questions (changer des réponses) ou flow.py back preview (corriger l'aperçu) ; « ne pas écrire » : sauter en citant l'auteur ; silence, option présélectionnée ou choix antérieur n'est pas un accord
7. **compte rendu** (`report`, obligatoire) : donner le chemin et ce qui a vraiment été enregistré, dont ce qui reste inferred ; rien écrit : le dire ; sans accès fichier, donner le JSON à copier et dire que rien n'est enregistré
8. **retour** (`handback`, obligatoire) : pas de question de suite : rendre la main au skill appelant avec un résumé d'une ligne de ce qui est maintenant connu (ou que rien n'a été écrit) ; il reprend son propre flow là où il s'était arrêté, sans redemander ce qui était décidé
