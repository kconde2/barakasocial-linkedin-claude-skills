# LinkedIn Image Infographic

**Inès · Visuels - Infographies** crée les infographies de ton [équipe éditoriale](../../README.fr.md#ton-équipe-éditoriale).

[← Tous les skills](../../README.fr.md) · [English](README.md)

Transforme les faits de ton post en infographie qui finit sur une chute : comparatif, avant / après, cases (2 cases empilées, grille 2×2) ou iceberg.

**Prérequis :** un post terminé. Aucun compte BarakaSocial nécessaire.

[Installer](#install) · [Utiliser](#use) · [Exemples à copier](#examples)

<a id="install"></a>
## Installer ce skill

**Dans Claude Code ou Codex**, copie cette demande dans une conversation :

```text
Installe linkedin-image-infographic dans mes skills personnels pour ce client.
Dépôt : https://github.com/kconde2/barakasocial-linkedin-claude-skills
Dossier : skills/linkedin-image-infographic
Utilise la version du dépôt et copie SKILL.md avec tout le dossier references/.
Lis les instructions avant l'installation. Si ce skill existe déjà,
compare son origine et son contenu avant de le remplacer.
Conserve mes préférences personnelles et ma configuration MCP.
```

**Dans Claude avec import ZIP :** télécharge le [ZIP preview.37](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.37/linkedin-image-infographic.zip) puis importe l'archive complète dans la gestion des skills. Les versions publiées après la preview.33 vérifient elles-mêmes les mises à jour (une fois toutes les 48 heures au plus, rien n'est remplacé sans ton accord) : installe l'une d'elles une fois à la main puis le skill te propose les suivantes.

Fonctionne seul ou via [Image Finder](../linkedin-image-finder/README.fr.md) qui décide si ton post a besoin d'une image et de quel type. Installe les deux pour le parcours complet.

<a id="use"></a>
## Utiliser le skill

Image fournie ou licence compatible : aucun justificatif demandé. Les crédits et filigranes restent en place. Même si les droits sont inconnus, tu peux chercher, préparer, afficher et choisir un rendu normal sans justificatif. Avant le transfert, un avertissement en gras accompagne le visuel exact. Dans la même question, choisis de continuer malgré l'incertitude, de changer d'image ou d'annuler. L'association au brouillon BarakaSocial exige un accord distinct après l'aperçu reçu. Aucun envoi à LinkedIn. Un aperçu privé reste local. Si l'usage est interdit ou incompatible, le skill propose une alternative.

```text
Utilise linkedin-image-infographic.
Fais-moi une infographie pour ce post :
[colle ton post]
```

**Ce que tu obtiens :** la variante conseillée avec sa raison (ou celle que tu nommes) puis 3 pistes dans un tableau (miniature maquette, découpage, texte exact de chaque case, case de la chute, raison). Le découpage suit les temps du post et la section `Winning layouts` de ton playbook privé quand elle existe, sans question en plus. Tu choisis, tu modifies, tu demandes d'autres pistes, tu changes de variante ou tu reviens au type d'image. Le skill écrit ensuite le prompt final (fond blanc, texte noir en gros, accents rouges, vertical 4:5), génère l'image si ton agent sait le faire, sinon te donne le prompt, puis contrôle le résultat.

Seuls les faits et chiffres de ton post ou ceux que tu fournis avec une source sont utilisés : aucun chiffre inventé. Chaque infographie finit par une chute en gros en bas. Le skill te prévient avant une liste, une checklist ou un tutoriel qui expliquent au lieu de frapper. Si tu en as un, ton playbook visuel privé (`~/.config/barakasocial/visual-playbook.md`) est lu pour les preuves. Rien ne sera publié.

**Étape suivante :** À la fin de chaque exécution, le skill propose en une question les étapes suivantes possibles du processus BarakaSocial (lancé seul : enregistrer le post et l'infographie en brouillon dans BarakaSocial, un autre type d'image), la recommandée en premier, puis attend ton choix. L'enregistrement d'un brouillon dans BarakaSocial se fait seulement avec ton accord explicite. Rien n'est jamais programmé ni publié.

<a id="examples"></a>
## Demandes prêtes à copier

### Choisir la variante toi-même

```text
Utilise linkedin-image-infographic.
Fais une infographie iceberg pour ce post, 5 pistes :
[post]
```

### Via Image Finder

```text
Utilise linkedin-image-finder pour ce post. Je veux une infographie :
[post]
```

[Lire les instructions du skill](SKILL.md) · [Retour au catalogue](../../README.fr.md)
