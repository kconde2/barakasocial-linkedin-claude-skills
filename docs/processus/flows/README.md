# Workflows verrouillés

24 skills suivent un workflow fixe, décrit dans leur `scripts/flow.json` et imposé par leur `scripts/flow.py` : l'agent démarre un mode, valide chaque étape dans l'ordre, cite les mots de l'auteur aux étapes qui lui reviennent et ne revient en arrière que par une boucle déclarée. Ces pages sont générées par `scripts/build_flow_diagrams.py` ; `tests/test_flow_diagrams.py` échoue si un diagramme ne correspond plus au code.

Topic Finder n'est pas verrouillé.

## Carte du système

Un état par skill ; une flèche par suite possible d'un skill à l'autre (les suites déclarées dans `flow.json`, nommées, sinon la ligne du skill dans `references/process.md`). Chaque skill a sa propre carte d'étapes, listée plus bas.

```mermaid
stateDiagram-v2
    direction LR
    state "Accueil · Onboarding" as g0
    state "Sujet · Topic Finder" as g1
    state "Angle · Angle Finder" as g2
    state "Rédaction" as g3 {
        state "Post Writer" as k_post_writer
        state "Post Writer Sales" as k_post_writer_sales
        state "Post Writer From Image" as k_post_writer_from_image
        state "Takeaway Line" as k_takeaway_line
        k_post_writer --> k_takeaway_line
        k_post_writer --> k_post_writer_sales
        k_post_writer --> k_post_writer_from_image
        k_post_writer_from_image --> k_takeaway_line
        k_takeaway_line --> k_post_writer
    }
    state "Verdict" as g4 {
        state "Post Analyzer" as k_post_analyzer
        state "Post Compare Top" as k_post_compare_top
        k_post_analyzer --> k_post_compare_top
        k_post_compare_top --> k_post_analyzer
    }
    state "Image" as g5 {
        state "Image Finder" as k_image_finder
        state "Image Meme" as k_image_meme
        state "Image Meme Programmerhumor" as k_image_meme_programmerhumor
        state "Image Meme Imgflip" as k_image_meme_imgflip
        state "Image Meme Human" as k_image_meme_human
        state "Image Meme Caption" as k_image_meme_caption
        state "Image Photo" as k_image_photo
        state "Image Infographic" as k_image_infographic
        k_image_finder --> k_image_meme
        k_image_finder --> k_image_photo
        k_image_finder --> k_image_infographic
        k_image_meme --> k_image_finder
        k_image_meme --> k_image_meme_caption
        k_image_meme --> k_image_meme_programmerhumor
        k_image_meme --> k_image_meme_human
        k_image_meme --> k_image_meme_imgflip
        k_image_photo --> k_image_finder
        k_image_meme_caption --> k_image_finder
        k_image_meme_caption --> k_image_meme
        k_image_infographic --> k_image_finder
        k_image_meme_programmerhumor --> k_image_finder
        k_image_meme_programmerhumor --> k_image_meme
        k_image_meme_human --> k_image_finder
        k_image_meme_human --> k_image_meme
        k_image_meme_imgflip --> k_image_finder
        k_image_meme_imgflip --> k_image_meme
    }
    state "Commentaire" as g6 {
        state "Comment Writer" as k_comment_writer
        state "Comment Writer Own" as k_comment_writer_own
        state "Comment Writer Reply" as k_comment_writer_reply
        state "Comment Writer External" as k_comment_writer_external
        k_comment_writer --> k_comment_writer_own
        k_comment_writer --> k_comment_writer_reply
        k_comment_writer --> k_comment_writer_external
    }
    state "Revue · Performance Review" as g7
    state "Profil · Profile Optimizer" as g8
    state "Hors parcours" as g9 {
        state "Hook Generator" as k_hook_generator
        state "Preferences" as k_preferences
        k_hook_generator --> k_preferences
    }
    [*] --> g0
    g0 --> g1
    g0 --> g3
    g1 --> g3
    g1 --> g2
    g2 --> g3
    g2 --> g1
    g3 --> g6
    g3 --> g4
    g3 --> g9
    g3 --> g2
    g3 --> g5
    g9 --> g6
    g9 --> g4
    g9 --> g3
    g4 --> g6
    g4 --> g5
    g4 --> g3
    g4 --> g9
    g5 --> g6
    g5 --> g3
    g7 --> g1
    g7 --> g3
    g8 --> g1
    g8 --> g3
    g8 --> g9
```

## Cartes des skills

Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, un retour ou l'arrêt) · ● début, ◉ fin.

| Skill | Mode | Libellé | Étapes |
| --- | --- | --- | --- |
| [linkedin-angle-finder](linkedin-angle-finder.md) | `direct` | angles d'une matière | 8 |
| [linkedin-angle-finder](linkedin-angle-finder.md) | `routed` | angles appelés par un autre skill (retour à l'appelant) | 8 |
| [linkedin-comment-writer](linkedin-comment-writer.md) | `external` | autre publication | 1 |
| [linkedin-comment-writer](linkedin-comment-writer.md) | `first` | premier commentaire | 1 |
| [linkedin-comment-writer](linkedin-comment-writer.md) | `routed` | premier commentaire (appelé par un autre skill) | 1 |
| [linkedin-comment-writer](linkedin-comment-writer.md) | `second` | deuxième commentaire | 1 |
| [linkedin-comment-writer](linkedin-comment-writer.md) | `manage` | commentaire en attente | 1 |
| [linkedin-comment-writer](linkedin-comment-writer.md) | `reply` | réponse à un commentaire | 1 |
| [linkedin-comment-writer-external](linkedin-comment-writer-external.md) | `external` | autre publication | 6 |
| [linkedin-comment-writer-own](linkedin-comment-writer-own.md) | `first` | premier commentaire | 9 |
| [linkedin-comment-writer-own](linkedin-comment-writer-own.md) | `routed` | premier commentaire (appelé par un autre skill) | 10 |
| [linkedin-comment-writer-own](linkedin-comment-writer-own.md) | `second` | deuxième commentaire | 11 |
| [linkedin-comment-writer-own](linkedin-comment-writer-own.md) | `manage` | commentaire en attente | 6 |
| [linkedin-comment-writer-reply](linkedin-comment-writer-reply.md) | `reply` | réponse à un commentaire | 6 |
| [linkedin-hook-generator](linkedin-hook-generator.md) | `full` | accroches | 14 |
| [linkedin-image-finder](linkedin-image-finder.md) | `full` | trouver une image pour un post | 13 |
| [linkedin-image-finder](linkedin-image-finder.md) | `routed` | image pour un post déjà relu, appelée par une autre skill | 11 |
| [linkedin-image-infographic](linkedin-image-infographic.md) | `direct` | infographie, appel direct | 10 |
| [linkedin-image-infographic](linkedin-image-infographic.md) | `routed` | infographie, routée par linkedin-image-finder | 8 |
| [linkedin-image-meme](linkedin-image-meme.md) | `direct` | mème, appel direct | 10 |
| [linkedin-image-meme](linkedin-image-meme.md) | `routed` | mème, routé par linkedin-image-finder | 7 |
| [linkedin-image-meme](linkedin-image-meme.md) | `edit` | édition d'un mème déjà choisi par l'appelant | 3 |
| [linkedin-image-meme-caption](linkedin-image-meme-caption.md) | `routed` | Montage légendé pour Image Meme | 7 |
| [linkedin-image-meme-caption](linkedin-image-meme-caption.md) | `direct` | Montage légendé en direct | 13 |
| [linkedin-image-meme-human](linkedin-image-meme-human.md) | `routed` | Visages humains pour Image Meme | 7 |
| [linkedin-image-meme-human](linkedin-image-meme-human.md) | `direct` | Visages humains en direct | 13 |
| [linkedin-image-meme-imgflip](linkedin-image-meme-imgflip.md) | `routed` | recherche Imgflip pour linkedin-image-meme | 6 |
| [linkedin-image-meme-imgflip](linkedin-image-meme-imgflip.md) | `direct` | recherche Imgflip, appel direct | 12 |
| [linkedin-image-meme-programmerhumor](linkedin-image-meme-programmerhumor.md) | `routed` | recherche ProgrammerHumor pour linkedin-image-meme | 6 |
| [linkedin-image-meme-programmerhumor](linkedin-image-meme-programmerhumor.md) | `direct` | recherche ProgrammerHumor, appel direct | 12 |
| [linkedin-image-photo](linkedin-image-photo.md) | `direct` | photo, appel direct | 9 |
| [linkedin-image-photo](linkedin-image-photo.md) | `routed` | photo, routée par linkedin-image-finder | 7 |
| [linkedin-onboarding](linkedin-onboarding.md) | `full` | onboarding complet | 10 |
| [linkedin-onboarding](linkedin-onboarding.md) | `jit` | juste à temps (une section) | 8 |
| [linkedin-performance-review](linkedin-performance-review.md) | `review` | revue de ce qui a marché | 8 |
| [linkedin-post-analyzer](linkedin-post-analyzer.md) | `ask` | choix du mode (invocation nue) | 1 |
| [linkedin-post-analyzer](linkedin-post-analyzer.md) | `analyze` | analyser seulement | 11 |
| [linkedin-post-analyzer](linkedin-post-analyzer.md) | `correct` | analyser et corriger | 14 |
| [linkedin-post-analyzer](linkedin-post-analyzer.md) | `save` | enregistrer le diagnostic | 11 |
| [linkedin-post-analyzer](linkedin-post-analyzer.md) | `read` | lire un diagnostic existant | 7 |
| [linkedin-post-analyzer](linkedin-post-analyzer.md) | `routed` | analyse appelée par un autre skill (retour à l'appelant) | 9 |
| [linkedin-post-analyzer](linkedin-post-analyzer.md) | `routed_correct` | analyse et corrections appelées par un autre skill (retour à l'appelant) | 12 |
| [linkedin-post-compare-top](linkedin-post-compare-top.md) | `direct` | brouillon comparé à mes meilleurs posts | 7 |
| [linkedin-post-compare-top](linkedin-post-compare-top.md) | `routed` | comparaison appelée par un autre skill (retour à l'appelant) | 7 |
| [linkedin-post-writer](linkedin-post-writer.md) | `verdict` | verdict sur un post écrit | 6 |
| [linkedin-post-writer](linkedin-post-writer.md) | `fix` | correction ciblée | 7 |
| [linkedin-post-writer](linkedin-post-writer.md) | `refine` | affinage du texte de l'auteur | 9 |
| [linkedin-post-writer](linkedin-post-writer.md) | `full` | parcours complet | 17 |
| [linkedin-post-writer](linkedin-post-writer.md) | `compose` | rédaction directe | 7 |
| [linkedin-post-writer-from-image](linkedin-post-writer-from-image.md) | `full` | post à partir d'une image | 18 |
| [linkedin-post-writer-from-image](linkedin-post-writer-from-image.md) | `compose` | rédaction directe depuis une image | 13 |
| [linkedin-post-writer-sales](linkedin-post-writer-sales.md) | `full` | post de vente | 17 |
| [linkedin-post-writer-sales](linkedin-post-writer-sales.md) | `verdict` | verdict sur un post de vente écrit | 6 |
| [linkedin-post-writer-sales](linkedin-post-writer-sales.md) | `edit` | correction d'un post de vente | 8 |
| [linkedin-preferences](linkedin-preferences.md) | `direct` | préférences relevées ou gérées à la demande de l'auteur | 7 |
| [linkedin-preferences](linkedin-preferences.md) | `routed` | préférence repérée par un autre skill (retour à l'appelant) | 7 |
| [linkedin-profile-optimizer](linkedin-profile-optimizer.md) | `rewrite` | titre, À propos (et bannière) | 16 |
| [linkedin-profile-optimizer](linkedin-profile-optimizer.md) | `banner` | bannière seule | 9 |
| [linkedin-profile-optimizer](linkedin-profile-optimizer.md) | `analysis` | analyse seule | 5 |
| [linkedin-takeaway-line](linkedin-takeaway-line.md) | `full` | phrase à emporter | 10 |
| [linkedin-takeaway-line](linkedin-takeaway-line.md) | `routed` | phrase à emporter appelée par un autre skill (retour à l'appelant) | 8 |
