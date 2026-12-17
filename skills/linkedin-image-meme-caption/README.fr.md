# LinkedIn Image Meme Caption

**Léo · Visuels - Montage légendé**

Version `0.1.0-preview.37` · [Tous les skills](../../README.fr.md) · [English](README.md)

Crée un mème carré à partir de vraies photos. Place une photo au-dessus d'une légende sur fond blanc avec une chute en plus gros. Compare deux objets ou des personnages différents sous un titre sur deux lignes séparées par des traits noirs avec les photos à gauche et le texte à droite. Tu peux aussi placer un titre centré en gras sur fond blanc au-dessus d'une scène réaliste avec une seule bulle blanche bordée de noir. Déplace la bulle et dirige sa pointe vers la personne qui parle sans masquer les visages.

<a id="install"></a>
## Installer

Version candidate locale : copie `skills/linkedin-image-meme-caption` sans les README dans le dossier de skills de ton client. Le skill fonctionne seul. En option : [Image Meme](../linkedin-image-meme/README.fr.md) pour comparer les sources et [Image Finder](../linkedin-image-finder/README.fr.md) pour choisir le type d'image. Le rendu demande Python 3.9+, Pillow 9.1+ et une police TrueType grasse. Aucun compte requis pour un texte collé.

## Utiliser

Image fournie ou licence compatible : aucun justificatif demandé. Les crédits et filigranes restent en place. Même si les droits sont inconnus, tu peux chercher, préparer, afficher et choisir un rendu normal sans justificatif. Avant le transfert, un avertissement en gras accompagne le visuel exact. Dans la même question, choisis de continuer malgré l'incertitude, de changer d'image ou d'annuler. L'association au brouillon BarakaSocial exige un accord distinct après l'aperçu reçu. Aucun envoi à LinkedIn. Un aperçu privé reste local. Si l'usage est interdit ou incompatible, le skill propose une alternative.

> Utilise linkedin-image-meme-caption avec mes photos. Compare le bureau prévu et le bureau réel. Propose deux montages pour ce post : [texte].

Regarde la galerie dans la conversation avant de choisir. Un numéro sélectionne un montage. « go » ouvre les choix. Utilise tes photos ou des originaux inspectés. Vérifie les droits, le consentement et la vie privée pour chaque photo. Aucune donnée personnelle ni citation inventée attribuée à une personne réelle. Tout refus exclut la photo. Avec BarakaSocial, valide le brouillon sans date et l'envoi puis confirme séparément l'association après avoir vu l'aperçu envoyé. Aucune programmation ni publication.

Pour le rendu local, consulte le manifeste et les coordonnées dans [SKILL.md](SKILL.md). Lance `python3 scripts/caption.py items.json new-gallery` depuis le dossier du skill. Vérifie `gallery.html` et les PNG. Raccourcis le texte qui déborde au lieu de le couper.
