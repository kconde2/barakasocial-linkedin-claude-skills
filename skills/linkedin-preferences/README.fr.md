# LinkedIn Preferences

**Précilia · Préférences**, la gardienne de tes préférences dans ton [équipe éditoriale](../../README.fr.md#ton-équipe-éditoriale), qui retient ce que tu préfères, seulement quand tu l'as validé.

[← Tous les skills](../../README.fr.md) · [English](README.md)

Quand tu dis « je préfère », « toujours », « jamais » ou quand tu corriges la forme d'un texte écrit par un skill (des guillemets, une tournure, une mise en forme), Précilia te propose la règle exacte à retenir, avec sa portée et un exemple. Tu la valides, la refuses ou la précises. Seules les règles validées vont dans ton profil. Tous les skills d'écriture les appliquent ensuite d'office.

**Prérequis :** aucun compte. Un client qui peut lire et écrire ton profil privé (`~/.config/barakasocial/editorial-profile.json`) ; sinon la règle t'est donnée à copier.

[Installer](#install) · [Utiliser](#use) · [Exemples à copier](#examples)

<a id="install"></a>
## Installer ce skill

**Dans Claude Code ou Codex**, copie cette demande dans une conversation :

```text
Installe linkedin-preferences dans mes skills personnels pour ce client.
Dépôt : https://github.com/kconde2/barakasocial-linkedin-claude-skills
Dossier : skills/linkedin-preferences
Utilise la version du dépôt et copie SKILL.md avec tous les dossiers references/ et scripts/.
Lis les instructions avant l'installation. Si ce skill existe déjà,
compare son origine et son contenu avant de le remplacer.
Conserve mes préférences personnelles et ma configuration MCP.
```

**Dans Claude avec import ZIP :** télécharge le [ZIP preview.33](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.33/linkedin-preferences.zip) une fois cette version publiée puis importe l'archive complète dans la gestion des skills. Les versions publiées après la preview.33 vérifient elles-mêmes les mises à jour (une fois toutes les 48 heures au plus, rien n'est remplacé sans ton accord) : installe l'une d'elles une fois à la main puis le skill te propose les suivantes.

<a id="use"></a>
## Utiliser le skill

Tu peux le lancer toi-même ou choisir « Retenir une préférence » dans les suites proposées à la fin de Post Writer, Post Writer Sales, Post Writer From Image, Hook Generator, Takeaway Line, Post Analyzer, Post Compare Top ou Profile Optimizer. Ces skills ne te le proposent que si tu as dit une préférence ou corrigé la forme de leur texte.

**Ce que tu obtiens :** un tableau, une ligne par règle :

| Colonne | Ce qu'elle dit |
| --- | --- |
| Action | Ajouter, corriger ou retirer une règle |
| Règle | Le texte exact qui sera écrit dans ton profil |
| Portée | Posts, commentaires, images, profil ou tout |
| Exemple | Avant → après, pris dans la conversation |
| Doublon ou conflit | Une règle déjà là ou une ligne confirmée de ton playbook qu'elle contredit |

Puis une question par règle : valider, refuser ou préciser. Préciser réécrit la règle avec tes mots et te la remontre.

**Les règles qu'il suit :**

- Rien n'est écrit sans ton oui, donné après la question, règle par règle. Jamais de « tout valider ».
- La règle écrite est exactement celle que tu as vue.
- Une règle refusée n'est plus proposée, sauf si tu la redemandes.
- Une préférence est ton choix, pas un résultat mesuré : elle ne va jamais dans ton playbook. Une correction de fait n'est pas une préférence.
- Il n'écrit que ton profil privé. Il ne modifie ni tes posts ni ton playbook ni ton compte : appliquer une nouvelle règle à ton post en cours passe par Post Writer, avec sa propre question d'enregistrement.

**Étape suivante :** appliquer les règles au post en cours (Post Writer), une autre préférence ou arrêter. Appelé par un autre skill, il lui rend la main.

<a id="examples"></a>
## Demandes à copier

### Retenir une préférence

```text
Utilise linkedin-preferences.
Retiens que je préfère les guillemets droits "" aux « » dans mes posts.
```

### Relever les préférences de la conversation

```text
Utilise linkedin-preferences.
Relève les corrections de forme que j'ai faites dans cette conversation.
```

### Voir et gérer mes préférences

```text
Utilise linkedin-preferences.
Montre-moi mes préférences enregistrées.
```

[Lire les instructions du skill](SKILL.md) · [Retour au catalogue](../../README.fr.md)
