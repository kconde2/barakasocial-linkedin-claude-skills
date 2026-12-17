# LinkedIn Image Finder

**Iris · Visuels**, la directrice artistique de ton [équipe éditoriale](../../README.fr.md#ton-équipe-éditoriale).

[Catalogue](../../README.md) · [Français](README.fr.md) · [English](README.md)

Vérifier que le post est prêt, décider s'il lui faut une image et de quel type (Photo contextuelle, mème, infographie, image générée) puis passer la main au bon spécialiste ou proposer des pistes générées et donner le prompt.

<a id="install"></a>
## Installation

```text
Installe linkedin-image-finder, linkedin-image-photo, linkedin-image-meme, linkedin-image-meme-programmerhumor, linkedin-image-meme-caption, linkedin-image-meme-human, linkedin-image-meme-imgflip et linkedin-image-infographic
Repository: https://github.com/kconde2/barakasocial-linkedin-claude-skills
Folders: skills/linkedin-image-finder, skills/linkedin-image-photo, skills/linkedin-image-meme, skills/linkedin-image-meme-programmerhumor, skills/linkedin-image-meme-caption, skills/linkedin-image-meme-human, skills/linkedin-image-meme-imgflip and skills/linkedin-image-infographic
Copy each complete folder, including references/ and scripts/.
If linkedin-meme-finder is installed, delete that old folder after installing linkedin-image-meme.
Compare existing installations before replacing them. Preserve personal preferences.
```

[ZIP preview.37](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.37/linkedin-image-finder.zip)

Image Finder confie chaque type d'image à son spécialiste : [Image Photo](../linkedin-image-photo/README.fr.md) pour les photos réelles, [Image Meme](../linkedin-image-meme/README.fr.md) pour les mèmes (ex-Meme Finder : supprime l'ancien dossier `linkedin-meme-finder` après l'avoir installé) et [Image Infographic](../linkedin-image-infographic/README.fr.md) pour les infographies. Pour un mème, les sources sont demandées dans le même appel que le type, en bloc à choix multiple : ProgrammerHumor (mèmes déjà montés pour les développeurs, conseillé, en premier), Imgflip (modèles vides), Visages humains et Montage légendé, sans option « les deux » à part. Le nombre de propositions vaut pour chaque source cochée. Image Meme lance les spécialistes choisis : [Image Meme ProgrammerHumor](../linkedin-image-meme-programmerhumor/README.fr.md), [Image Meme Human](../linkedin-image-meme-human/README.fr.md), [Image Meme Caption](../linkedin-image-meme-caption/README.fr.md) et [Image Meme Imgflip](../linkedin-image-meme-imgflip/README.fr.md). [Performance Review](../linkedin-performance-review/README.fr.md) construit le playbook privé que ce skill lit.

[Photo contextuelle](../linkedin-image-photo/README.fr.md) est un type dans Image Finder : une vraie photo sans texte ajouté, pas une scène générée. Pour un mème, choisis [Montage légendé](../linkedin-image-meme-caption/README.fr.md) : une photo au-dessus d'une légende sur fond blanc ou un titre puis deux lignes avec photos contrastées à gauche et texte à droite. Les sujets peuvent être différents. Installe le spécialiste de chaque parcours ou utilise-le directement. Si tu nommes le format, la question n'est pas reposée.

[Visages humains](../linkedin-image-meme-human/README.fr.md) compare deux réactions de la même personne. Nomme cette source pour la choisir directement. La galerie précède les boutons. Historique local seulement après association vérifiée.

## Utilisation

Image fournie ou licence compatible : aucun justificatif demandé. Les crédits et filigranes restent en place. Même si les droits sont inconnus, tu peux chercher, préparer, afficher et choisir un rendu normal sans justificatif. Avant le transfert, un avertissement en gras accompagne le visuel exact. Dans la même question, choisis de continuer malgré l'incertitude, de changer d'image ou d'annuler. L'association au brouillon BarakaSocial exige un accord distinct après l'aperçu reçu. Aucun envoi à LinkedIn. Un aperçu privé reste local. Si l'usage est interdit ou incompatible, le skill propose une alternative.

```text
Utilise linkedin-image-finder pour ce post :
[coller le post]
```

Le skill vérifie d'abord le post : un post faible se corrige avant toute image et certains posts n'en ont pas besoin. Il conseille ensuite un type d'image avec sa raison et te laisse choisir : Photo contextuelle (Image Photo), mème (Image Meme), infographie (Image Infographic), image générée (fausse photo, cases, scène, faux écran, gérée ici), mélange ou pas d'image. Chaque type donne trois pistes par défaut. Le tableau des propositions s'affiche dans la conversation (dans Hermes desktop avec sa directive d'aperçu, jamais une liste de grandes images). Quand ton agent ne l'affiche qu'à la fin de sa réponse, le skill te demande de regarder puis de dire go ou de répondre par un numéro et pose la question seulement ensuite. Pour une image générée il écrit le prompt final et la génère si ton agent sait le faire, sinon il te donne le prompt à utiliser dans un autre outil.

Le skill choisit aussi le découpage de l'image en cases (3 cases empilées, grille 2×2, texte en haut + réaction en dessous…) en comptant les temps du post, avec la chute dans la dernière case. Si ton playbook privé contient une section `Winning layouts (apply by default)`, il applique ces lignes sans te redemander et signale en une ligne toute proposition qui s'en écarte. Tu peux toujours demander autre chose. Les propositions arrivent toujours dans un tableau : miniature (ou maquette rapide si l'image n'existe pas encore), découpage, texte exact de chaque case, case de la chute et raison.

Les choix s'affichent comme de vraies questions quand l'agent le permet (Claude Code, Codex) et comme des listes numérotées ailleurs. Les aperçus des images sont montrés avant chaque choix.

Pas de compte BarakaSocial requis pour un texte fourni. Le connecteur est nécessaire pour lire un post enregistré. Ton playbook privé reste dans `~/.config/barakasocial/visual-playbook.md` et n'est jamais inclus dans un ZIP. Rien ne sera publié.

**Étape suivante :** Le journal visuel privé est tenu seulement si tu le demandes. À la fin de chaque exécution, le skill propose en une question les étapes suivantes possibles du processus BarakaSocial (enregistrer le post et son image en brouillon dans BarakaSocial, recommandé si le connecteur est disponible ; une autre image), la recommandée en premier, puis attend ton choix. L'enregistrement d'un brouillon dans BarakaSocial se fait seulement avec ton accord explicite. Rien n'est jamais programmé ni publié.
