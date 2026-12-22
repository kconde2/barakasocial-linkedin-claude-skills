# LinkedIn Comment Writer

**Côme · Commentaires**

[← Catalogue](../../README.fr.md) · [English](README.md)

Côme garde le contexte et passe la main. Un identifiant seul désigne le post sans dire si tu veux ajouter un commentaire ou répondre. Il ne te demande que l'intention. Si tu fournis aussi un commentaire reçu, il passe à Rita. Après une demande de premier commentaire depuis la rédaction ou le choix d'image, le résultat revient au skill de départ.

« Mon post d'aujourd'hui » désigne une publication du profil LinkedIn personnel dans le fuseau du compte. Le skill vérifie la date de publication sur toutes les pages. S'il y a plusieurs résultats, il te demande lequel. Le numéro personnel `postNumber` est distinct du lien public, de l'UUID et de la destination.

Ton post : texte, référence claire à un échange accessible ou identifiant BarakaSocial avec connexion. Toute écriture exige une vérification de l'identifiant. Post tiers : texte fourni obligatoire, y compris dans un échange déjà accessible. Un lien ne suffit pas. Aucune recherche sur LinkedIn ou dans BarakaSocial.

<a id="install"></a>
## Installer

Installe aussi le spécialiste voulu : [Mona](../linkedin-comment-writer-own/README.fr.md#install), [Rita](../linkedin-comment-writer-reply/README.fr.md#install), [Oscar](../linkedin-comment-writer-external/README.fr.md#install). La mise à jour de Côme ne les installe pas.

Copie le dossier complet `skills/linkedin-comment-writer` du dépôt dans tes skills personnels avec `SKILL.md`, `scripts/` et `references/`. Vérifie toute installation existante avant remplacement.

Après publication : [ZIP preview.39](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.39/linkedin-comment-writer.zip).

<a id="use"></a>
## Utiliser

```text
linkedin-comment-writer : Post #42, Léa écrit : « Et les 30 jours ? »
```
