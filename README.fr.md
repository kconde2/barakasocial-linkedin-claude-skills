# Claude Skills for LinkedIn · BarakaSocial

[English](README.md) | **Français**

Trouver des sujets et des accroches, rédiger ou relire un post ou améliorer son profil. Seize skills gratuits qui travaillent avec ta matière et répondent dans ta langue.

[Skills](#skills) · [Installation](#installation) · [Personnalisation](#personnalisation) · [Documentation](#documentation)

## Skills

Ouvre la fiche d'un skill pour retrouver sa description, son installation et un exemple d'utilisation.

| Je veux… | Skill | Installer | Compte BarakaSocial |
| --- | --- | --- | --- |
| Dire aux skills qui je suis, ma cible, mes preuves et mon offre, une section à la fois | [Onboarding](skills/linkedin-onboarding/README.fr.md) | [Installer](skills/linkedin-onboarding/README.fr.md#install) | Pas nécessaire |
| Trouver des sujets ou préparer une campagne | [Topic Finder](skills/linkedin-topic-finder/README.fr.md) | [Installer](skills/linkedin-topic-finder/README.fr.md#install) | Pas nécessaire |
| Trouver une meilleure ouverture | [Hook Generator](skills/linkedin-hook-generator/README.fr.md) | [Installer](skills/linkedin-hook-generator/README.fr.md#install) | Pas nécessaire |
| Transformer mes notes en post complet | [Post Writer](skills/linkedin-post-writer/README.fr.md) | [Installer](skills/linkedin-post-writer/README.fr.md#install) | Pas nécessaire |
| Vendre mon offre dans un post : une histoire vraie, le changement, la preuve puis le prix et le lien | [Post Writer Sales](skills/linkedin-post-writer-sales/README.fr.md) | [Installer](skills/linkedin-post-writer-sales/README.fr.md#install) | Pas nécessaire |
| Écrire un post à partir d'une image que j'ai déjà (mème, capture, photo) | [Post Writer From Image](skills/linkedin-post-writer-from-image/README.fr.md) | [Installer](skills/linkedin-post-writer-from-image/README.fr.md#install) | Pas nécessaire |
| Écrire le premier commentaire sous mon propre post | [Comment Writer](skills/linkedin-comment-writer/README.fr.md) | [Installer](skills/linkedin-comment-writer/README.fr.md#install) | Pas nécessaire |
| Ajouter à un post terminé une phrase que le lecteur retient | [Takeaway Line](skills/linkedin-takeaway-line/README.fr.md) | [Installer](skills/linkedin-takeaway-line/README.fr.md#install) | Pas nécessaire |
| Comprendre quoi améliorer dans un brouillon | [Post Analyzer](skills/linkedin-post-analyzer/README.fr.md) | [Installer](skills/linkedin-post-analyzer/README.fr.md#install) | Nécessaire, avec le connecteur MCP |
| Améliorer mon profil LinkedIn | [Profile Optimizer](skills/linkedin-profile-optimizer/README.fr.md) | [Installer](skills/linkedin-profile-optimizer/README.fr.md#install) | Facultatif |
| Trouver un visuel pour mon post | [Image Finder](skills/linkedin-image-finder/README.fr.md) | [Installer](skills/linkedin-image-finder/README.fr.md#install) | Pas nécessaire |
| Trouver et monter un mème | [Image Meme](skills/linkedin-image-meme/README.fr.md) | [Installer](skills/linkedin-image-meme/README.fr.md#install) | Pas nécessaire |
| Trouver des mèmes déjà montés pour les développeurs sur ProgrammerHumor | [Image Meme ProgrammerHumor](skills/linkedin-image-meme-programmerhumor/README.fr.md) | [Installer](skills/linkedin-image-meme-programmerhumor/README.fr.md#install) | Pas nécessaire |
| Trouver des modèles de mèmes vides sur Imgflip | [Image Meme Imgflip](skills/linkedin-image-meme-imgflip/README.fr.md) | [Installer](skills/linkedin-image-meme-imgflip/README.fr.md#install) | Pas nécessaire |
| Transformer les faits de mon post en infographie | [Image Infographic](skills/linkedin-image-infographic/README.fr.md) | [Installer](skills/linkedin-image-infographic/README.fr.md#install) | Pas nécessaire |
| Voir ce qui a marché dans mes derniers posts | [Performance Review](skills/linkedin-performance-review/README.fr.md) | [Installer](skills/linkedin-performance-review/README.fr.md#install) | Nécessaire, avec le connecteur MCP |

L'analyse utilise les critères actuels et le calcul du score de BarakaSocial. Une note ne prédit pas la portée. Aucun de ces skills ne publie de post.

Post Writer est le point d'entrée de l'écriture : il confie les posts de vente et d'opportunité à Post Writer Sales (5 temps : une histoire humaine vraie en tension, le pourquoi, la transformation, des preuves vraies, l'offre avec son prix et son lien), confie les posts construits sur une image que tu as déjà à Post Writer From Image (le texte raconte ce que l'image ne montre pas) et écrit les autres lui-même.

Les skills d'image partagent le préfixe `linkedin-image-*` : Image Finder décide si un post a besoin d'une image et de quel type puis confie les mèmes à Image Meme et les infographies à Image Infographic. **Meme Finder s'appelle désormais Image Meme** (`linkedin-image-meme`) : installe-le puis supprime l'ancien dossier `linkedin-meme-finder`.

Image Meme aiguille à son tour vers ses spécialistes de source : Image Meme ProgrammerHumor (mèmes déjà montés pour les développeurs) et Image Meme Imgflip (modèles vides). Tu coches les sources dans une seule question à choix multiple (ProgrammerHumor en premier, Imgflip), sans option « les deux » à part. Le nombre de propositions vaut pour chaque source : ProgrammerHumor et Imgflip avec 3 donnent deux tableaux de 3. Un mème déjà utilisé dans ta campagne ou ta série n'est jamais reproposé.

## Installation

1. Ouvre la fiche du skill qui t'intéresse.
2. Copie sa demande **Installer ce skill** dans Claude Code ou Codex.
3. Essaie l'exemple de cette même fiche avec ta propre matière.

**Tu utilises Claude avec import ZIP ?** Télécharge le [Topic Finder preview.26](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.26/linkedin-topic-finder.zip) ou retrouve les ZIP des autres skills dans le [guide d'installation](docs/guide.fr.md).

## Personnalisation

Indique ton public, ton ton et tes préférences. L'assistant demande seulement ce qui manque. La configuration reste facultative et commune aux skills d'écriture. [Onboarding](skills/linkedin-onboarding/README.fr.md) la remplit section par section (qui je suis, ma cible, mes preuves, mon offre, mes références) et tu peux t'arrêter puis reprendre. Ce n'est jamais un préalable : quand un skill a besoin d'une section manquante, il propose de la remplir sur place dans la conversation puis reprend la tâche là où elle s'était arrêtée.

> Personnalise ces skills LinkedIn pour les dirigeants de petites agences. Ton direct, humour léger et aucune question finale automatique. Utilise ces préférences dans cette conversation.

[Conserver les préférences pour la suite](docs/guide.fr.md#personnaliser-les-skills)

## Workflows verrouillés

14 skills suivent un workflow fixe : les étapes de chaque mode, leur ordre, les étapes qui te reviennent et les boucles que tu peux demander sont écrites dans le `scripts/flow.json` du skill. Le `scripts/flow.py` du skill sert de garde-fou : il refuse une étape tant que les précédentes ne sont pas faites ou sautées avec une raison, exige tes propres mots pour tes choix et un oui donné après la question pour enregistrer ou associer une image, puis affiche la ligne « Étape n/N » que l'assistant montre à chaque étape. Hook Generator et Topic Finder ne sont pas verrouillés. Voir [tous les workflows en diagramme](docs/processus/flows/README.md).

## Documentation

- [Guide d'utilisation](docs/guide.fr.md) : installation, exemples, personnalisation et mises à jour.
- [Outils MCP](docs/mcp-tools.fr.md) : outils disponibles et parcours d'analyse.
- [Tests et contribution](docs/contributing.fr.md) : cas de recette, workflows verrouillés et fabrication des ZIP.
- [Workflows verrouillés](docs/processus/flows/README.md) : un diagramme par skill et par mode, généré depuis `flow.json`.

Créé par [BarakaSocial](https://barakasocial.com). Gratuit sous [licence MIT](LICENSE). Indépendant d'Anthropic et de LinkedIn.


### Topic Finder : preview.12

La preview.12 ajoute le parcours thèmes et public → idée ou objectif du post → traitement → sujets. Les grandes idées restent facultatives. Utilise le ZIP versionné indiqué ci-dessus. La mise à jour est manuelle et conserve le profil privé séparé du skill.
