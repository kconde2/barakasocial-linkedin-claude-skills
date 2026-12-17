# LinkedIn Image Meme

**Mehdi · Visuels - Mèmes** choisit et retouche les mèmes de ton [équipe éditoriale](../../README.fr.md#ton-équipe-éditoriale).

[Catalogue](../../README.fr.md) · [Français](README.fr.md) · [English](README.md)

Aiguilleur des sources de mèmes : demander où chercher (mèmes déjà montés ProgrammerHumor, modèles vides Imgflip, Visages humains et Montage légendé) et combien par source, lancer les spécialistes de source, afficher un tableau par source puis monter le mème choisi.

> **Nouveau nom.** Meme Finder (`linkedin-meme-finder`) s'appelle désormais Image Meme (`linkedin-image-meme`), comme tous les skills d'image (`linkedin-image-*`). Installe le nouveau dossier puis supprime l'ancien dossier `linkedin-meme-finder` pour que ton agent ne charge pas deux skills de mèmes.

<a id="install"></a>
## Installation

```text
Installe linkedin-image-meme, linkedin-image-meme-programmerhumor, linkedin-image-meme-caption, linkedin-image-meme-human et linkedin-image-meme-imgflip
Repository: https://github.com/kconde2/barakasocial-linkedin-claude-skills
Folders: skills/linkedin-image-meme, skills/linkedin-image-meme-programmerhumor, skills/linkedin-image-meme-caption, skills/linkedin-image-meme-human and skills/linkedin-image-meme-imgflip
Copy each complete folder.
If linkedin-meme-finder is installed, delete that old folder after installing this one.
Compare existing installations before replacing them. Preserve personal preferences.
```

[ZIP preview.37](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.37/linkedin-image-meme.zip). Les versions publiées après la preview.33 vérifient elles-mêmes les mises à jour (une fois toutes les 48 heures au plus, rien n'est remplacé sans ton accord) : installe l'une d'elles une fois à la main puis le skill te propose les suivantes. Anciens ZIP sous l'ancien nom : [Meme Finder preview.16](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.16/linkedin-meme-finder.zip).

[Image Finder](../linkedin-image-finder/README.fr.md) décide si ton post a besoin d'une image et de quel type puis confie les mèmes à ce skill. Ce skill confie chaque source à son spécialiste : [Image Meme ProgrammerHumor](../linkedin-image-meme-programmerhumor/README.fr.md) pour les mèmes déjà montés pour les développeurs et [Image Meme Imgflip](../linkedin-image-meme-imgflip/README.fr.md) pour les modèles vides. Si un spécialiste manque, le skill le dit et propose de l'installer.

[Photo contextuelle](../linkedin-image-photo/README.fr.md) est un type dans Image Finder : une vraie photo sans texte ajouté, pas une scène générée. Pour un mème, choisis [Montage légendé](../linkedin-image-meme-caption/README.fr.md) : une photo au-dessus d'une légende sur fond blanc ou un titre puis deux lignes avec photos contrastées à gauche et texte à droite. Les sujets peuvent être différents. Installe le spécialiste de chaque parcours ou utilise-le directement. Si tu nommes le format, la question n'est pas reposée.

[Visages humains](../linkedin-image-meme-human/README.fr.md) compare deux réactions de la même personne. Nomme cette source pour la choisir directement. La galerie précède les boutons. Historique local seulement après association vérifiée.

## Utilisation

Image fournie ou licence compatible : aucun justificatif demandé. Les crédits et filigranes restent en place. Même si les droits sont inconnus, tu peux chercher, préparer, afficher et choisir un rendu normal sans justificatif. Avant le transfert, un avertissement en gras accompagne le visuel exact. Dans la même question, choisis de continuer malgré l'incertitude, de changer d'image ou d'annuler. L'association au brouillon BarakaSocial exige un accord distinct après l'aperçu reçu. Aucun envoi à LinkedIn. Un aperçu privé reste local. Si l'usage est interdit ou incompatible, le skill propose une alternative.

```text
Utilise linkedin-image-meme. Sources : ProgrammerHumor et Imgflip, 3 chacune, pour ce post :
[coller le post]
```

Les sources forment une seule question à choix multiple (ProgrammerHumor en premier et conseillé, Imgflip, Visages humains et Montage légendé), sans option « les deux » à part, posée avec le nombre. Le nombre vaut pour chaque source cochée : ProgrammerHumor et Imgflip avec 3 donnent 3 + 3 propositions dans deux tableaux, ProgrammerHumor d'abord. Une source ne complète jamais le quota de l'autre. Aucun mème n'apparaît dans les deux tableaux et aucun mème déjà utilisé dans ta campagne ou ta série ne revient. Les tableaux s'affichent dans la conversation (dans Hermes desktop avec sa directive d'aperçu). Quand ton agent ne les affiche qu'à la fin de sa réponse, il te demande de regarder puis de dire go ou de répondre par un numéro et pose la question seulement ensuite.

Les candidats sont classés selon leur découpage : d'abord les mèmes en cases nettes avec la chute dans la dernière case, ensuite les images en un seul bloc qui sont signalées. Le classement suit la section `Winning layouts` de ton playbook privé quand elle existe. Le tableau montre la miniature, le découpage, le texte proposé pour chaque case, la case de la chute et la raison. Le montage garde les cases avec une phrase courte par case.

Recherche web nécessaire. Montage selon les outils disponibles dans ton agent. Pas de clé API Imgflip ni de compte BarakaSocial requis pour un texte fourni. Le connecteur est nécessaire pour lire un post enregistré dans BarakaSocial. Trois propositions par source par défaut ou le nombre demandé. Rien ne sera publié.

**Étape suivante :** À la fin de chaque exécution, le skill propose en une question les étapes suivantes possibles du processus BarakaSocial (lancé seul : enregistrer le post et le mème en brouillon dans BarakaSocial, un autre type d'image), la recommandée en premier, puis attend ton choix. L'enregistrement d'un brouillon dans BarakaSocial se fait seulement avec ton accord explicite. Rien n'est jamais programmé ni publié.
