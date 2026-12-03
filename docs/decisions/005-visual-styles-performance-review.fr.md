# Pistes visuelles, styles et bilan de performance

Statut : implémenté en local sur la branche feat/visual-styles-performance-review. Ni poussé ni publié.

## Besoin

Kaba veut une chaîne de petits skills qui s'enchaînent, installables par n'importe qui, et qui s'améliore avec les résultats réels de chaque auteur.

Constats sur ses posts (novembre 2026) : les cartons utilisent des styles très différents (visuel maison, photos réalistes en cases, comparatif en deux colonnes, mème connu sous-titré). Ce qui revient, c'est l'humour et une chute visible. Les flops de la semaine du 16 novembre sont des visuels informatifs sans humour ou des posts avec lien externe et ton promo, même avec une bonne image. Une bonne image ne sauve pas un post faible et certains posts n'ont pas besoin d'image.

## Décisions

- Image Finder devient le parcours complet : post prêt ?, image utile ?, mécanisme et playbook, trois pistes dans des styles différents, prompt final, génération si l'agent sait le faire sinon remise du prompt, contrôle, journal.
- Un skill par processus, un fichier par style. Les styles vivent dans references/styles.md : ajouter un style ne demande pas de nouveau skill. Pas de skill Image Generator séparé : produire revient à écrire le prompt.
- Pas de skill Verdict séparé : Post Analyzer fait le diagnostic complet. Image Finder ne fait qu'un contrôle rapide et le suggère.
- Meme Finder reste inchangé (preview.16) et sert seulement quand la piste choisie est un mème existant.
- Nouveau skill Performance Review : compare meilleurs et moins bons posts via le MCP BarakaSocial (lecture seule, stats à 7 jours ou plus) et propose des changements au playbook.
- Le playbook et le journal sont privés, dans ~/.config/barakasocial/, jamais dans un ZIP. Statuts : hypothèse, confirmée (au moins deux bilans), abandonnée.

## Distribution

- Image Finder passe en preview.17 avec references/styles.md et references/playbook.md.
- Les helpers de mise à jour preview.15 et preview.16 refusent les noms inconnus dans image-updates.json. Ajouter Performance Review à ce catalogue casserait les mises à jour des clients installés. Performance Review est donc livré sans helper dans cette preview et se met à jour à la main. Une famille de catalogue dédiée reste à décider.
- La liste autorisée du helper visuel reste inchangée (test dédié).

## À valider

- Parcours complet dans Claude Code et Codex sur un vrai post, avec et sans outil de génération d'images.
- Un bilan réel avec Performance Review sur le compte de Kaba.
- Fidélité des prompts des styles autres que la BD 3 cases.

## Note du 3 décembre 2026 : skills d'image par type

Décision prise après celles ci-dessus, qui restent l'historique.

- Tous les skills d'image prennent le préfixe `linkedin-image-*`. Meme Finder s'appelle désormais Image Meme (`linkedin-image-meme`) et passe en preview.17. Nouveau skill Image Infographic (`linkedin-image-infographic`) : comparatif, avant / après, iceberg, toujours avec une chute.
- Image Finder devient l'aiguilleur : après le verdict il demande le type d'image (mème, infographie, image générée, mélange, aucune) et charge le spécialiste. L'image générée reste dans Image Finder. Un futur `linkedin-image-generator` n'est pas créé pour l'instant.
- Les entrées publiées de `linkedin-meme-finder` (preview.15 et preview.16) restent dans image-updates.json sans modification. Image Meme et Image Infographic sont livrés sans helper et hors catalogue, comme Performance Review et Takeaway Line : les helpers publiés refusent les noms inconnus.
- La liste autorisée du helper visuel livré avec Image Finder preview.17 ajoute les deux nouveaux noms (en gardant `linkedin-meme-finder` pour l'historique). Le catalogue public n'ajoutera ces noms qu'une fois les clients preview.15 et preview.16 remplacés.
- Migration : installer `linkedin-image-meme` puis supprimer l'ancien dossier `linkedin-meme-finder`.

