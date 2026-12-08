# Workflows verrouillés

17 skills suivent un workflow fixe, décrit dans leur `scripts/flow.json` et imposé par leur `scripts/flow.py` : l'agent démarre un mode, valide chaque étape dans l'ordre, cite les mots de l'auteur aux étapes qui lui reviennent et ne revient en arrière que par une boucle déclarée. Ces pages sont générées par `scripts/build_flow_diagrams.py` ; `tests/test_flow_diagrams.py` échoue si un diagramme ne correspond plus au code.

Topic Finder n'est pas verrouillé.

Légende : `[[ double bordure ]]` étape obligatoire (ne peut pas être sautée) · `[ simple ]` étape que l'agent peut sauter en disant pourquoi · 👤 étape de l'auteur (l'agent pose la question puis attend sa réponse) · 📌 matière réelle exigée (qui, quoi, quand) · flèche en pointillés : boucle que l'auteur peut demander, de l'étape d'où part la flèche vers une étape antérieure.

| Skill | Mode | Libellé | Étapes |
| --- | --- | --- | --- |
| [linkedin-angle-finder](linkedin-angle-finder.md) | `direct` | angles d'une matière | 8 |
| [linkedin-angle-finder](linkedin-angle-finder.md) | `routed` | angles appelés par un autre skill (retour à l'appelant) | 8 |
| [linkedin-comment-writer](linkedin-comment-writer.md) | `first` | premier commentaire | 9 |
| [linkedin-comment-writer](linkedin-comment-writer.md) | `routed` | premier commentaire (appelé par un autre skill) | 10 |
| [linkedin-comment-writer](linkedin-comment-writer.md) | `second` | deuxième commentaire | 6 |
| [linkedin-comment-writer](linkedin-comment-writer.md) | `reply` | réponse à un commentaire | 6 |
| [linkedin-hook-generator](linkedin-hook-generator.md) | `full` | accroches | 14 |
| [linkedin-image-finder](linkedin-image-finder.md) | `full` | trouver une image pour un post | 13 |
| [linkedin-image-finder](linkedin-image-finder.md) | `routed` | image pour un post déjà relu, appelée par une autre skill | 11 |
| [linkedin-image-infographic](linkedin-image-infographic.md) | `direct` | infographie, appel direct | 10 |
| [linkedin-image-infographic](linkedin-image-infographic.md) | `routed` | infographie, routée par linkedin-image-finder | 8 |
| [linkedin-image-meme](linkedin-image-meme.md) | `direct` | mème, appel direct | 10 |
| [linkedin-image-meme](linkedin-image-meme.md) | `routed` | mème, routé par linkedin-image-finder | 7 |
| [linkedin-image-meme](linkedin-image-meme.md) | `edit` | édition d'un mème déjà choisi par l'appelant | 3 |
| [linkedin-image-meme-imgflip](linkedin-image-meme-imgflip.md) | `routed` | recherche Imgflip pour linkedin-image-meme | 6 |
| [linkedin-image-meme-imgflip](linkedin-image-meme-imgflip.md) | `direct` | recherche Imgflip, appel direct | 12 |
| [linkedin-image-meme-programmerhumor](linkedin-image-meme-programmerhumor.md) | `routed` | recherche ProgrammerHumor pour linkedin-image-meme | 6 |
| [linkedin-image-meme-programmerhumor](linkedin-image-meme-programmerhumor.md) | `direct` | recherche ProgrammerHumor, appel direct | 12 |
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
| [linkedin-post-writer-from-image](linkedin-post-writer-from-image.md) | `full` | post à partir d'une image | 18 |
| [linkedin-post-writer-sales](linkedin-post-writer-sales.md) | `full` | post de vente | 17 |
| [linkedin-post-writer-sales](linkedin-post-writer-sales.md) | `verdict` | verdict sur un post de vente écrit | 6 |
| [linkedin-post-writer-sales](linkedin-post-writer-sales.md) | `edit` | correction d'un post de vente | 8 |
| [linkedin-profile-optimizer](linkedin-profile-optimizer.md) | `rewrite` | titre, À propos (et bannière) | 16 |
| [linkedin-profile-optimizer](linkedin-profile-optimizer.md) | `banner` | bannière seule | 9 |
| [linkedin-profile-optimizer](linkedin-profile-optimizer.md) | `analysis` | analyse seule | 5 |
| [linkedin-takeaway-line](linkedin-takeaway-line.md) | `full` | phrase à emporter | 10 |
| [linkedin-takeaway-line](linkedin-takeaway-line.md) | `routed` | phrase à emporter appelée par un autre skill (retour à l'appelant) | 8 |
