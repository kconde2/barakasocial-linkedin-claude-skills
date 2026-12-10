# LinkedIn Takeaway Line

**Flora · Formules**, la spécialiste des phrases à emporter de ton [équipe éditoriale](../../README.fr.md#ton-équipe-éditoriale).

[← Tous les skills](../../README.fr.md) · [English](README.md)

Vérifie si ton post terminé contient une phrase à emporter (une phrase que le lecteur retient et peut citer). N'en ajoute une que si elle sert le post.

**Prérequis :** un post terminé. Aucun compte BarakaSocial nécessaire.

[Installer](#install) · [Utiliser](#use) · [Exemples à copier](#examples)

<a id="install"></a>
## Installer ce skill

**Dans Claude Code ou Codex**, copie cette demande dans une conversation :

```text
Installe linkedin-takeaway-line dans mes skills personnels pour ce client.
Dépôt : https://github.com/kconde2/barakasocial-linkedin-claude-skills
Dossier : skills/linkedin-takeaway-line
Utilise la version du dépôt et copie SKILL.md avec tout le dossier references/.
Lis les instructions avant l'installation. Si ce skill existe déjà,
compare son origine et son contenu avant de le remplacer.
Conserve mes préférences personnelles et ma configuration MCP.
```

**Dans Claude avec import ZIP :** télécharge le [ZIP preview.33](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.33/linkedin-takeaway-line.zip) puis importe l'archive complète dans la gestion des skills. Elle contient `SKILL.md` avec deux références communes. Les versions publiées après la preview.33 vérifient elles-mêmes les mises à jour (une fois toutes les 48 heures au plus, rien n'est remplacé sans ton accord) : installe l'une d'elles une fois à la main puis le skill te propose les suivantes.

<a id="use"></a>
## Utiliser le skill

Une fois ton post écrit (avec [Post Writer](../linkedin-post-writer/README.fr.md) ou à la main), copie cet exemple :

```text
Utilise linkedin-takeaway-line.
Ce post a-t-il une phrase à emporter ? Sinon propose-m'en sans toucher au reste :
[colle ton post]
```

**Ce que tu obtiens :** les phrases à emporter déjà présentes citées mot pour mot, un verdict en une ligne (déjà présente, peut en gagner une, n'en a pas besoin, sujet trop faible) puis si c'est utile 3 propositions tirées de ton post. Pour chacune : le procédé, l'endroit où l'insérer et le post modifié prêt à copier. Tu choisis, tu modifies, tu demandes d'autres propositions ou tu refuses.

Le skill ajoute ou remplace une seule ligne. Il n'invente jamais de chiffre, de citation ni de souvenir. Une phrase à emporter ne sauve pas un sujet faible : dans ce cas il te renvoie vers Post Writer ou Post Analyzer. Si tu en as un, ton playbook d'écriture privé (`~/.config/barakasocial/writing-playbook.md`) est lu pour savoir si les formules marchent chez toi.

**Étape suivante :** À la fin de chaque exécution, le skill propose en une question les étapes suivantes possibles du processus BarakaSocial (image, analyse officielle, enregistrement en brouillon), la recommandée en premier, puis attend ton choix. L'enregistrement d'un brouillon dans BarakaSocial se fait seulement avec ton accord explicite. Rien n'est jamais programmé ni publié.

<a id="examples"></a>
## Demandes prêtes à copier

### Plus de propositions

```text
Utilise linkedin-takeaway-line.
Propose 5 phrases à emporter pour ce post, en commençant par les contrastes :
[post]
```

### Une phrase qui porte aussi l'image

```text
Utilise linkedin-takeaway-line.
Trouve une phrase à emporter pour ce post et dis-moi si elle pourrait aussi être le texte de son image :
[post]
```

[Lire les instructions du skill](SKILL.md) · [Retour au catalogue](../../README.fr.md)
