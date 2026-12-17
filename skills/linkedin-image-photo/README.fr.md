# LinkedIn Image Photo

**Félix · Visuels - Photos**

[Tous les skills](../../README.fr.md) · [English](README.md)

Trouve une vraie photo qui apporte quelque chose à ton post : un lieu, un objet, une personne, un document ou une ambiance. Pas de légende ajoutée ni d'image générée. Tu vois les photos dans un tableau avant de choisir. Chaque ligne explique quel détail compte, qui a pris la photo et ce qui autorise son utilisation.

<a id="install"></a>
## Installer

Depuis le dépôt, copie `skills/linkedin-image-photo` dans le dossier des skills de ton client avec `SKILL.md`, `scripts/` et `references/` sans les README. Python 3 assure le suivi des étapes. Le skill fonctionne seul si tu fournis le post. Ajoute [Image Finder](../linkedin-image-finder/README.fr.md) pour comparer les types de visuels ou [Comment Writer](../linkedin-comment-writer/README.fr.md) pour un premier commentaire.

## Utiliser

> Utilise linkedin-image-photo pour ce post sur la fermeture de l'atelier. Compare mes deux photos de la clé. Ne cherche pas sur Internet. [post]

> Trouve trois vraies photos qui font sentir le silence du quai après le dernier train. Montre-moi les sources et les licences. [post]

Le skill utilise la recherche native si elle est disponible ou seulement les photos que tu autorises. Il doit pouvoir examiner les originaux et te montrer les aperçus. Si les droits, la confidentialité ou le lien avec le récit restent incertains, il écarte la photo. Un numéro choisit une ligne. « Go » affiche les choix.

Aucun compte requis. Appelé par Image Finder, le skill lui rend le résultat sans rien enregistrer. Utilisé seul avec BarakaSocial, il demande ton accord avant d'envoyer la photo au brouillon puis à nouveau après l'aperçu envoyé pour l'associer. Les nouveaux brouillons sont sans date. Rien n'est programmé ni publié.
