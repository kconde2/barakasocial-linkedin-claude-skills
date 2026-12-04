# LinkedIn Image Meme

[Catalogue](../../README.fr.md) · [Français](README.fr.md) · [English](README.md)

Chercher des mèmes sur le Web (modèles vides Imgflip ou mèmes déjà montés ProgrammerHumor), afficher les images et leurs textes puis monter le candidat choisi.

> **Nouveau nom.** Meme Finder (`linkedin-meme-finder`) s'appelle désormais Image Meme (`linkedin-image-meme`), comme tous les skills d'image (`linkedin-image-*`). Installe le nouveau dossier puis supprime l'ancien dossier `linkedin-meme-finder` pour que ton agent ne charge pas deux skills de mèmes.

<a id="install"></a>
## Installation

```text
Installe linkedin-image-meme
Repository: https://github.com/kconde2/barakasocial-linkedin-claude-skills
Folders: skills/linkedin-image-meme
Copy the complete folder.
If linkedin-meme-finder is installed, delete that old folder after installing this one.
Compare existing installations before replacing them. Preserve personal preferences.
```

[ZIP preview.19](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.19/linkedin-image-meme.zip). Cette preview n'a pas de vérification automatique des mises à jour : mets-la à jour à la main. Anciens ZIP sous l'ancien nom : [Meme Finder preview.16](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.16/linkedin-meme-finder.zip).

[Image Finder](../linkedin-image-finder/README.fr.md) décide si ton post a besoin d'une image et de quel type puis confie les mèmes à ce skill.

## Utilisation

```text
Utilise linkedin-image-meme. Propose trois mèmes avec leurs images et leurs textes pour ce post :
[coller le post]
```

Les candidats sont classés selon leur découpage : d'abord les mèmes en cases nettes avec la chute dans la dernière case, ensuite les images en un seul bloc qui sont signalées. Le classement suit la section `Winning layouts` de ton playbook privé quand elle existe. Le tableau montre la miniature, le découpage, le texte proposé pour chaque case, la case de la chute et la raison. Le montage garde les cases avec une phrase courte par case.

Recherche web nécessaire. Montage selon les outils disponibles dans ton agent. Pas de clé API Imgflip ni de compte BarakaSocial requis pour un texte fourni. Le connecteur est nécessaire pour lire un post enregistré dans BarakaSocial. Trois propositions par défaut ou le nombre demandé. Rien ne sera publié.

**Étape suivante :** À la fin de chaque exécution, le skill propose en une question les étapes suivantes possibles du processus BarakaSocial (lancé seul : enregistrer le post et le mème en brouillon dans BarakaSocial, un autre type d'image), la recommandée en premier, puis attend ton choix. L'enregistrement d'un brouillon dans BarakaSocial se fait seulement avec ton accord explicite. Rien n'est jamais programmé ni publié.
