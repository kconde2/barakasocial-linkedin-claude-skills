# linkedin-image-photo

Workflow verrouillé de `linkedin-image-photo` : 2 modes. Page générée par `scripts/build_flow_diagrams.py` depuis `skills/linkedin-image-photo/scripts/flow.json` (ne pas la modifier à la main). Le script `scripts/flow.py` du skill refuse une étape tant que les précédentes ne sont pas faites ou sautées et affiche la ligne « Étape n/N ».

Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

## Mode `direct` · photo, appel direct (9 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start direct`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Image Photo · direct" as skill {
        state "1. contexte" as s_inputs
        state "2. recherche" as s_search
        state "3. sources et droits" as s_rights
        state "4. galerie" as s_gallery
        state "👤 5. choix" as s_choice
        state "6. contrôle" as s_verify
        state "👤 7. envoi" as s_save
        state "👤 8. association" as s_attach
        state "👤 9. suite" as s_next
        [*] --> s_inputs
        s_inputs --> s_search
        s_search --> s_rights
        s_rights --> s_gallery
        s_gallery --> s_choice
        s_choice --> s_verify
        s_verify --> s_save
        s_save --> s_attach
        s_attach --> s_next
        s_choice --> s_search : boucle
        s_verify --> s_search : boucle
        s_save --> s_search : boucle
        s_attach --> s_search : boucle
        s_next --> s_search : boucle
        s_next --> [*]
    }
    [*] --> skill
    state suite <<choice>>
    skill --> suite : 👤 suite
    state "Comment Writer · first" as k_comment_writer
    suite --> k_comment_writer : Premier commentaire (Comment Writer)
    suite --> skill : Une autre photo (retour à 2. recherche)
    state "Image Finder · full" as k_image_finder
    suite --> k_image_finder : Un autre type d'image (Image Finder)
    suite --> [*] : Arrêter ici
    class s_verify,s_save,s_attach optional
```

Boucles : 5. choice vers 2. search ; 6. verify vers 2. search ; 7. save vers 2. search ; 8. attach vers 2. search ; 9. next vers 2. search.

1. **contexte** (`inputs`, obligatoire) : Reprendre le texte et les choix transmis sans redemander. Identifier le détail à montrer. Pour les décisions manquantes, source et nombre en blocs séparés dans la même question native.
2. **recherche** (`search`, obligatoire) : Photos réelles sans légende ajoutée : lieu, objet, personne, document ou ambiance. Recherche native sans données privées ou photos autorisées uniquement. Écarter les clichés génériques.
3. **sources et droits** (`rights`, obligatoire) : Inspecter la source, le contexte, les personnes, la confidentialité et les crédits. Écarter les usages interdits ou incompatibles et les images trompeuses. Image fournie ou licence compatible : usage normal. Droits inconnus : préparation, rendu normal et choix sans justificatif, sans prétendre à une autorisation.
4. **galerie** (`gallery`, obligatoire) : Afficher dans la conversation une vignette par ligne avec numéro, lien au texte, source, crédit et statut des droits. Sans résultat, expliquer la limite. Finir le tour sur « Regardez, puis dites go ou donnez votre choix ».
5. **choix** (`choice`, obligatoire, 👤 auteur, accord frais) : Après affichage : numéro, nouvelle recherche, sa propre photo, autre type ou arrêt. Go ouvre la carte sans rien choisir : clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible, sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message. Sans outil natif, options numérotées dans le chat. Attendre la réponse.
6. **contrôle** (`verify`, sautable avec une raison) : Vérifier et montrer le fichier choisi, son contexte, ses droits et son crédit. Sauter seulement sans photo retenue.
7. **envoi** (`save`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : Avant tout transfert du visuel exact affiché : image fournie ou licence compatible et droits inconnus sans justificatif ; garder les crédits ; usage interdit ou incompatible : écarter et proposer une alternative ; jamais d'aperçu privé. Droits inconnus : afficher en gras à côté du visuel : \*\*Les droits de réutilisation de cette image n'ont pas pu être vérifiés. Il vous appartient de vérifier que vous pouvez l'utiliser.\*\* Dans la question normale d'envoi : continuer malgré l'incertitude, changer ou annuler. Seul le choix explicite de continuer permet le transfert, sans validation supplémentaire des droits. Accord explicite après la question pour envoyer cette photo au brouillon BarakaSocial désigné ou créer un brouillon sans date et y envoyer la photo. Jamais de publication ni de programmation. Montrer l'aperçu reçu et finir le tour. Sauter sur refus ou sans connecteur autorisé ou fichier validé.
8. **association** (`attach`, sautable avec une raison, 👤 auteur, accord frais, sautable sans citation si la condition est remplie) : Ajout direct autorisé via attach_approved_images : vérifier le résultat puis done attach --receipt sans réutiliser un oui ; si une décision est requise, arrêter et montrer le nouvel aperçu. Parcours historique : Nouvel accord explicite après l'aperçu pour associer cette photo au brouillon. Remplacement sur choix explicite uniquement. Vérifier par relecture. Sauter sur refus ou sans envoi. ; vérifier avec get_post_images sur le brouillon exact avant tout historique
9. **suite** (`next`, obligatoire, 👤 auteur) : Proposer les suites pertinentes avec flow.py offer, arrêt en dernier. Premier commentaire uniquement si le post est enregistré. Go ouvre la carte. Attendre le choix puis utiliser flow.py done next --choice \<id\> --answer \<réponse\>.

Suites déclarées (👤 suite, vérifiées par `flow.py offer` puis `flow.py done --choice`) :

- `comment` · Premier commentaire (Comment Writer) : passe la main à `linkedin-comment-writer` (first)
- `other` · Une autre photo : retour à l'étape `search`
- `type` · Un autre type d'image (Image Finder) : passe la main à `linkedin-image-finder` (full)
- `stop` · Arrêter ici : fin du parcours

## Mode `routed` · photo, routée par linkedin-image-finder (7 étapes)

Démarrage : `python3 <skill-dir>/scripts/flow.py start routed`

```mermaid
stateDiagram-v2
    classDef optional stroke-dasharray:5 4
    state "Image Photo · routed" as skill {
        state "1. contexte" as s_inputs
        state "2. recherche" as s_search
        state "3. sources et droits" as s_rights
        state "4. galerie" as s_gallery
        state "👤 5. choix" as s_choice
        state "6. contrôle" as s_verify
        state "7. retour au routeur" as s_handback
        [*] --> s_inputs
        s_inputs --> s_search
        s_search --> s_rights
        s_rights --> s_gallery
        s_gallery --> s_choice
        s_choice --> s_verify
        s_verify --> s_handback
        s_choice --> s_search : boucle
        s_verify --> s_search : boucle
        s_handback --> s_search : boucle
        s_handback --> [*]
    }
    [*] --> skill
    skill --> [*]
    class s_verify optional
```

Boucles : 5. choice vers 2. search ; 6. verify vers 2. search ; 7. handback vers 2. search.

1. **contexte** (`inputs`, obligatoire) : Reprendre le texte et les choix transmis sans redemander. Identifier le détail à montrer. Pour les décisions manquantes, source et nombre en blocs séparés dans la même question native.
2. **recherche** (`search`, obligatoire) : Photos réelles sans légende ajoutée : lieu, objet, personne, document ou ambiance. Recherche native sans données privées ou photos autorisées uniquement. Écarter les clichés génériques.
3. **sources et droits** (`rights`, obligatoire) : Inspecter la source, le contexte, les personnes, la confidentialité et les crédits. Écarter les usages interdits ou incompatibles et les images trompeuses. Image fournie ou licence compatible : usage normal. Droits inconnus : préparation, rendu normal et choix sans justificatif, sans prétendre à une autorisation.
4. **galerie** (`gallery`, obligatoire) : Afficher dans la conversation une vignette par ligne avec numéro, lien au texte, source, crédit et statut des droits. Sans résultat, expliquer la limite. Finir le tour sur « Regardez, puis dites go ou donnez votre choix ».
5. **choix** (`choice`, obligatoire, 👤 auteur, accord frais) : Après affichage : numéro, nouvelle recherche, sa propre photo, autre type ou arrêt. Go ouvre la carte sans rien choisir : clarify dans Hermes, AskUserQuestion dans Claude Code, request_user_input dans Codex quand il est disponible, sinon request_user_input_async en recopiant la question et ses options numérotées dans le dernier message. Sans outil natif, options numérotées dans le chat. Attendre la réponse.
6. **contrôle** (`verify`, sautable avec une raison) : Vérifier et montrer le fichier choisi, son contexte, ses droits et son crédit. Sauter seulement sans photo retenue.
7. **retour au routeur** (`handback`, obligatoire) : Rendre à linkedin-image-finder le fichier vérifié avec statut et crédit ou la raison de l'absence de photo. Aucun envoi ni association ici. ; transmettre avec chaque visuel les sources, crédits, statut des droits et restrictions, même après retouche
