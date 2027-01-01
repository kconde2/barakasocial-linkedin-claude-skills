# Claude Skills for LinkedIn · BarakaSocial

> **Découverte** : Le skill part de ce que tu apportes, même sans idée. Si ton intention est claire, il la reprend. Si toi seul peux la préciser, il te pose une question liée à ta situation. Le brief interne contient le sujet et l'intention ainsi que les faits et ton point de vue quand ils sont connus. Si tu demandes un texte, tu obtiens un seul post par défaut. Les variantes et le parcours guidé restent disponibles sur demande. Aucun enregistrement ni transfert sans accord.

Une histoire raconte directement ce qui se passe. Aucun dialogue, conflit ou retournement n'est obligatoire.

[English](README.md) | **Français**

Ton équipe éditoriale LinkedIn, dans Claude, Codex ou Hermes.

Dans une même conversation, ton choix B3 suit le relais entre spécialistes. Choisir ne donne pas l'accord de transfert. Si tu demandes explicitement d'ajouter l'image déjà vue à un brouillon vide, le connecteur compatible peut le faire sans seconde question quand les règles le permettent. Sinon tu confirmes après le dépôt.

25 skills qui travaillent comme une rédaction : chacun a son rôle, suit ses étapes et passe le relais au suivant.

Chaque skill est un agent spécialisé de l'équipe : ton assistant prend son rôle quand la tâche l'exige.

Trouver des sujets et des accroches, rédiger ou relire un post ou améliorer son profil : les skills sont gratuits, travaillent avec ta matière et répondent dans ta langue.

[Équipe](#ton-équipe-éditoriale) · [Skills](#skills) · [Installation](#installation) · [Personnalisation](#personnalisation) · [Documentation](#documentation)

## Ton équipe éditoriale

Chaque membre de l'équipe est un skill. Son nom technique ne change pas.

| Membre | Rôle | Skill |
| --- | --- | --- |
| **Suzie · Sujets** | T'aide à choisir un sujet de discussion ou à réexaminer une conviction à partir de faits nouveaux | [`linkedin-topic-finder`](skills/linkedin-topic-finder/README.fr.md) |
| **Angèle · Angles** | La chercheuse d'angles, qui tourne ta matière dans tous les sens | [`linkedin-angle-finder`](skills/linkedin-angle-finder/README.fr.md) |
| **Rémi · Rédacteur** | Le rédacteur | [`linkedin-post-writer`](skills/linkedin-post-writer/README.fr.md) |
| **Vincent · Rédacteur - Vente** | Écrit les posts de vente | [`linkedin-post-writer-sales`](skills/linkedin-post-writer-sales/README.fr.md) |
| **Imane · Rédactrice - Image** | Écrit un post à partir d'une image | [`linkedin-post-writer-from-image`](skills/linkedin-post-writer-from-image/README.fr.md) |
| **Achille · Accroches** | Le spécialiste des accroches | [`linkedin-hook-generator`](skills/linkedin-hook-generator/README.fr.md) |
| **Flora · Formules** | La spécialiste des phrases à emporter | [`linkedin-takeaway-line`](skills/linkedin-takeaway-line/README.fr.md) |
| **Rachel · Relectrice** | La relectrice, qui dit si c'est prêt | [`linkedin-post-analyzer`](skills/linkedin-post-analyzer/README.fr.md) |
| **Corentin · Comparateur** | Le comparateur, qui met ton brouillon face à tes meilleurs posts | [`linkedin-post-compare-top`](skills/linkedin-post-compare-top/README.fr.md) |
| **Iris · Visuels** | La directrice artistique | [`linkedin-image-finder`](skills/linkedin-image-finder/README.fr.md) |
| **Mehdi · Visuels - Mèmes** | Choisit et retouche les mèmes | [`linkedin-image-meme`](skills/linkedin-image-meme/README.fr.md) |
| **Philippe · Visuels - Imgflip** | Cherche des modèles de mèmes sur Imgflip | [`linkedin-image-meme-imgflip`](skills/linkedin-image-meme-imgflip/README.fr.md) |
| **Violette · Visuels - Visages humains** | Compare deux réactions de la même personne | [`linkedin-image-meme-human`](skills/linkedin-image-meme-human/README.fr.md) |
| **Hugo · Visuels - ProgrammerHumor** | Cherche des mèmes de développeurs | [`linkedin-image-meme-programmerhumor`](skills/linkedin-image-meme-programmerhumor/README.fr.md) |
| **Félix · Visuels - Photos** | Trouve des photos réelles sans texte ajouté | [`linkedin-image-photo`](skills/linkedin-image-photo/README.fr.md) |
| **Léo · Visuels - Montage légendé** | Associe des photos réelles aux mots de ton post | [`linkedin-image-meme-caption`](skills/linkedin-image-meme-caption/README.fr.md) |
| **Inès · Visuels - Infographies** | Crée les infographies | [`linkedin-image-infographic`](skills/linkedin-image-infographic/README.fr.md) |
| **Côme · Commentaires** | Choisir le bon spécialiste du commentaire | [`linkedin-comment-writer`](skills/linkedin-comment-writer/README.fr.md) |
| **Mona · Commentaires - Mes publications** | Ajouter ou gérer un commentaire sous mon post | [`linkedin-comment-writer-own`](skills/linkedin-comment-writer-own/README.fr.md) |
| **Rita · Commentaires - Réponses** | Répondre à une personne sous mon post ou celui d'un tiers | [`linkedin-comment-writer-reply`](skills/linkedin-comment-writer-reply/README.fr.md) |
| **Oscar · Commentaires - Autres publications** | Commenter le post de quelqu'un d'autre | [`linkedin-comment-writer-external`](skills/linkedin-comment-writer-external/README.fr.md) |
| **Anaïs · Analyste** | L'analyste des résultats | [`linkedin-performance-review`](skills/linkedin-performance-review/README.fr.md) |
| **Prosper · Profil** | Le conseiller de profil | [`linkedin-profile-optimizer`](skills/linkedin-profile-optimizer/README.fr.md) |
| **Alice · Accueil** | L'accueil, qui apprend à te connaître | [`linkedin-onboarding`](skills/linkedin-onboarding/README.fr.md) |
| **Précilia · Préférences** | La gardienne de tes préférences, qui retient ce que tu as validé | [`linkedin-preferences`](skills/linkedin-preferences/README.fr.md) |

## Skills

Ouvre la fiche d'un skill pour retrouver sa description, son installation et un exemple d'utilisation.

| Je veux… | Skill | Installer | Compte BarakaSocial |
| --- | --- | --- | --- |
| Dire aux skills qui je suis, ma cible, mes preuves et mon offre, une section à la fois | [Onboarding](skills/linkedin-onboarding/README.fr.md) | [Installer](skills/linkedin-onboarding/README.fr.md#install) | Pas nécessaire |
| Trouver des sujets ou préparer une campagne | [Topic Finder](skills/linkedin-topic-finder/README.fr.md) | [Installer](skills/linkedin-topic-finder/README.fr.md#install) | Pas nécessaire |
| Trouver les différents angles cachés dans ma matière (actu, notes, histoire) avant d'écrire | [Angle Finder](skills/linkedin-angle-finder/README.fr.md) | [Installer](skills/linkedin-angle-finder/README.fr.md#install) | Pas nécessaire |
| Trouver une meilleure ouverture | [Hook Generator](skills/linkedin-hook-generator/README.fr.md) | [Installer](skills/linkedin-hook-generator/README.fr.md#install) | Pas nécessaire |
| Transformer mes notes en post complet | [Post Writer](skills/linkedin-post-writer/README.fr.md) | [Installer](skills/linkedin-post-writer/README.fr.md#install) | Pas nécessaire |
| Vendre mon offre dans un post : une histoire vraie, le changement, la preuve puis le prix et le lien | [Post Writer Sales](skills/linkedin-post-writer-sales/README.fr.md) | [Installer](skills/linkedin-post-writer-sales/README.fr.md#install) | Pas nécessaire |
| Écrire un post à partir d'une image que j'ai déjà (mème, capture, photo) | [Post Writer From Image](skills/linkedin-post-writer-from-image/README.fr.md) | [Installer](skills/linkedin-post-writer-from-image/README.fr.md#install) | Pas nécessaire |
| Choisir le bon spécialiste du commentaire | [Comment Writer](skills/linkedin-comment-writer/README.fr.md) | [Installer](skills/linkedin-comment-writer/README.fr.md#install) | Pas nécessaire |
| Ajouter ou gérer un commentaire sous mon post | [Comment Writer Own](skills/linkedin-comment-writer-own/README.fr.md) | [Installer](skills/linkedin-comment-writer-own/README.fr.md#install) | Pour gérer |
| Répondre à une personne sous mon post ou celui d'un tiers | [Comment Writer Reply](skills/linkedin-comment-writer-reply/README.fr.md) | [Installer](skills/linkedin-comment-writer-reply/README.fr.md#install) | Pas nécessaire |
| Commenter le post de quelqu'un d'autre | [Comment Writer External](skills/linkedin-comment-writer-external/README.fr.md) | [Installer](skills/linkedin-comment-writer-external/README.fr.md#install) | Pas nécessaire |
| Ajouter à un post terminé une phrase que le lecteur retient | [Takeaway Line](skills/linkedin-takeaway-line/README.fr.md) | [Installer](skills/linkedin-takeaway-line/README.fr.md#install) | Pas nécessaire |
| Comprendre quoi améliorer dans un brouillon | [Post Analyzer](skills/linkedin-post-analyzer/README.fr.md) | [Installer](skills/linkedin-post-analyzer/README.fr.md#install) | Nécessaire, avec le connecteur MCP |
| Savoir où en est mon brouillon face à mes meilleurs posts du même type | [Post Compare Top](skills/linkedin-post-compare-top/README.fr.md) | [Installer](skills/linkedin-post-compare-top/README.fr.md#install) | Conseillé, avec le connecteur MCP |
| Améliorer mon profil LinkedIn | [Profile Optimizer](skills/linkedin-profile-optimizer/README.fr.md) | [Installer](skills/linkedin-profile-optimizer/README.fr.md#install) | Facultatif |
| Trouver un visuel pour mon post | [Image Finder](skills/linkedin-image-finder/README.fr.md) | [Installer](skills/linkedin-image-finder/README.fr.md#install) | Pas nécessaire |
| Trouver et monter un mème | [Image Meme](skills/linkedin-image-meme/README.fr.md) | [Installer](skills/linkedin-image-meme/README.fr.md#install) | Pas nécessaire |
| Trouver des mèmes déjà montés pour les développeurs sur ProgrammerHumor | [Image Meme ProgrammerHumor](skills/linkedin-image-meme-programmerhumor/README.fr.md) | [Installer](skills/linkedin-image-meme-programmerhumor/README.fr.md#install) | Pas nécessaire |
| Trouver des modèles de mèmes vides sur Imgflip | [Image Meme Imgflip](skills/linkedin-image-meme-imgflip/README.fr.md) | [Installer](skills/linkedin-image-meme-imgflip/README.fr.md#install) | Pas nécessaire |
| Comparer des visages avec droits vérifiés | [Image Meme Human](skills/linkedin-image-meme-human/README.fr.md) | [Installer](skills/linkedin-image-meme-human/README.fr.md#install) | Pas nécessaire |
| Trouver une photo contextuelle sans légende | [Image Photo](skills/linkedin-image-photo/README.fr.md) | [Installer](skills/linkedin-image-photo/README.fr.md#install) | Pas nécessaire |
| Créer un montage légendé avec une ou deux photos | [Image Meme Caption](skills/linkedin-image-meme-caption/README.fr.md) | [Installer](skills/linkedin-image-meme-caption/README.fr.md#install) | Pas nécessaire |
| Transformer les faits de mon post en infographie | [Image Infographic](skills/linkedin-image-infographic/README.fr.md) | [Installer](skills/linkedin-image-infographic/README.fr.md#install) | Pas nécessaire |
| Voir ce qui a marché dans mes derniers posts | [Performance Review](skills/linkedin-performance-review/README.fr.md) | [Installer](skills/linkedin-performance-review/README.fr.md#install) | Nécessaire, avec le connecteur MCP |
| Que les skills retiennent mes préférences d'écriture (guillemets, tournures, mise en forme), seulement quand je les valide | [Preferences](skills/linkedin-preferences/README.fr.md) | [Installer](skills/linkedin-preferences/README.fr.md#install) | Pas nécessaire |

L'analyse utilise les critères actuels et le calcul du score de BarakaSocial. Une note ne prédit pas la portée. Aucun de ces skills ne publie de post.

Post Writer est le point d'entrée de l'écriture. Pour un nouveau post sans angle choisi, il demande d'abord à Angle Finder 5 à 6 angles vraiment différents (chacun ouvre sa propre discussion), tu en choisis un, puis il trouve l'histoire et la forme. Il garde ta voix et recommande une structure adaptée aux faits. Il confie les posts de vente et d'opportunité à Post Writer Sales (5 temps : une histoire humaine vraie en tension, le pourquoi, la transformation, des preuves vraies, l'offre avec son prix et son lien), confie les posts construits sur une image que tu as déjà à Post Writer From Image (le texte raconte ce que l'image ne montre pas) et écrit les autres lui-même.

Les skills d'image partagent le préfixe `linkedin-image-*` : Image Finder décide si un post a besoin d'une image et de quel type puis confie les photos réelles sans légende à Image Photo, les mèmes à Image Meme et les infographies à Image Infographic. **Meme Finder s'appelle désormais Image Meme** (`linkedin-image-meme`) : installe-le puis supprime l'ancien dossier `linkedin-meme-finder`.

Image Meme aiguille à son tour vers ses spécialistes de source : Image Meme ProgrammerHumor (mèmes déjà montés pour les développeurs), Image Meme Imgflip (modèles vides), Image Meme Human (Visages humains) et Image Meme Caption (Montage légendé). Tu coches les sources dans une seule question à choix multiple (ProgrammerHumor en premier, Imgflip, Visages humains et Montage légendé), sans option « les deux » à part. Le nombre de propositions vaut pour chaque source : ProgrammerHumor et Imgflip avec 3 donnent deux tableaux de 3. Un mème déjà utilisé dans ta campagne ou ta série n'est jamais reproposé.

Image fournie ou licence compatible : aucun justificatif demandé. Les crédits et filigranes restent en place. Même si les droits sont inconnus, tu peux chercher, préparer, afficher et choisir un rendu normal sans justificatif. Avant le transfert, un avertissement en gras accompagne le visuel exact. Dans la même question, choisis de continuer malgré l'incertitude, de changer d'image ou d'annuler. L'association au brouillon BarakaSocial exige un accord distinct après l'aperçu reçu. Aucun envoi à LinkedIn. Un aperçu privé reste local. Si l'usage est interdit ou incompatible, le skill propose une alternative.

## Installation

1. Ouvre la fiche du skill qui t'intéresse.
2. Copie sa demande **Installer ce skill** dans Claude Code ou Codex.
3. Essaie l'exemple de cette même fiche avec ta propre matière.

**Tu utilises Claude avec import ZIP ?** Télécharge le [Topic Finder preview.42](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.42/linkedin-topic-finder.zip) ou retrouve les ZIP des autres skills dans le [guide d'installation](docs/guide.fr.md).

## Personnalisation

Indique ton public, ton ton et tes préférences. L'assistant demande seulement ce qui manque. La configuration reste facultative et commune aux skills d'écriture. [Onboarding](skills/linkedin-onboarding/README.fr.md) la remplit section par section (qui je suis, ma cible, mes preuves, mon offre, mes références) et tu peux t'arrêter puis reprendre. Ce n'est jamais un préalable : quand un skill a besoin d'une section manquante, il propose de la remplir sur place dans la conversation puis reprend la tâche là où elle s'était arrêtée.

> Personnalise ces skills LinkedIn pour les dirigeants de petites agences. Ton direct, humour léger et aucune question finale automatique. Utilise ces préférences dans cette conversation.

[Conserver les préférences pour la suite](docs/guide.fr.md#personnaliser-les-skills)

## Workflows verrouillés

24 skills suivent un workflow fixe : les étapes de chaque mode, leur ordre, les étapes qui te reviennent et les boucles que tu peux demander sont écrites dans le `scripts/flow.json` du skill. Le `scripts/flow.py` du skill sert de garde-fou : il refuse une étape tant que les précédentes ne sont pas faites ou sautées avec une raison, exige tes propres mots pour tes choix et un oui donné après la question pour enregistrer ou associer une image, puis affiche la ligne « Étape n/N » que l'assistant montre à chaque étape. Topic Finder n'est pas verrouillé. Voir [tous les workflows en diagramme](docs/processus/flows/README.md) : une carte du système par étape, puis un diagramme d'états par skill. Chaque skill verrouillé embarque aussi sa propre carte dans `references/flow-map.md`, pour que l'assistant sache où il en est et ce qui peut venir après.

## Mises à jour

Les 25 skills vérifient eux-mêmes leurs mises à jour : une fois toutes les 48 heures au plus, quand un skill est utilisé dans un client qui autorise Python, le réseau et les fichiers locaux, il lit le catalogue officiel et propose une nouvelle version une seule fois, après ta tâche (Mettre à jour ou Plus tard). Rien n'est remplacé sans ton accord ; l'installation est vérifiée et l'ancienne version sauvegardée. Les 19 autres skills (Angle Finder, Comment Writer, Comment Writer External, Comment Writer Own, Comment Writer Reply, Image Infographic, Image Meme, Image Meme Caption, Image Meme Human, Image Meme Imgflip, Image Meme ProgrammerHumor, Image Photo, Onboarding, Performance Review, Post Compare Top, Post Writer From Image, Post Writer Sales, Preferences et Takeaway Line) utilisent le contrôle de `more-updates.json` : si tu as installé l'un d'eux en preview.33 ou avant, réinstalle-le une fois à la main puis il te proposera lui-même les suivantes. [Détails](docs/guide.fr.md#mettre-à-jour)

## Documentation

- [Guide d'utilisation](docs/guide.fr.md) : installation, exemples, personnalisation et mises à jour.
- [Outils MCP](docs/mcp-tools.fr.md) : outils disponibles et parcours d'analyse.
- [Tests et contribution](docs/contributing.fr.md) : cas de recette, workflows verrouillés et fabrication des ZIP.
- [Workflows verrouillés](docs/processus/flows/README.md) : carte du système par étape et un diagramme d'états par skill et par mode, générés depuis `flow.json` et `process.md`.

Créé par [BarakaSocial](https://barakasocial.com). Gratuit sous [licence MIT](LICENSE). Indépendant d'Anthropic et de LinkedIn.


### Topic Finder : preview.12

La preview.12 ajoute le parcours thèmes et public → idée ou objectif du post → traitement → sujets. Les grandes idées restent facultatives. Utilise le ZIP versionné indiqué ci-dessus. La mise à jour est manuelle et conserve le profil privé séparé du skill.
