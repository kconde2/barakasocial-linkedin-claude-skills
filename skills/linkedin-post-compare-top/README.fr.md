# LinkedIn Post Compare Top

**Corentin · Comparateur**, le comparateur de ton [équipe éditoriale](../../README.fr.md#ton-équipe-éditoriale), qui met ton brouillon face à tes meilleurs posts.

[← Tous les skills](../../README.fr.md) · [English](README.md)

Une seule question : ce brouillon, comparé à mes meilleurs posts du même type, il en est où ? Post Compare Top trouve la famille de ton brouillon (sujet, forme, ouverture, qui parle), le pose à côté de 3 à 5 de tes posts publiés de la même famille avec leurs impressions réelles, vérifie les ingrédients confirmés par ton playbook puis donne une seule correction prioritaire.

**Prérequis :** un compte BarakaSocial et son connecteur MCP pour lire ton brouillon et tes posts publiés. Sans connecteur, colle ton brouillon et tes posts de référence avec leurs impressions. Fonctionne au mieux avec un playbook d'écriture construit par [Performance Review](../linkedin-performance-review/README.fr.md).

[Installer](#install) · [Utiliser](#use) · [Exemples à copier](#examples)

<a id="install"></a>
## Installer ce skill

**Dans Claude Code ou Codex**, copie cette demande dans une conversation :

```text
Installe linkedin-post-compare-top dans mes skills personnels pour ce client.
Dépôt : https://github.com/kconde2/barakasocial-linkedin-claude-skills
Dossier : skills/linkedin-post-compare-top
Utilise la version du dépôt et copie SKILL.md avec tous les dossiers references/ et scripts/.
Lis les instructions avant l'installation. Si ce skill existe déjà,
compare son origine et son contenu avant de le remplacer.
Conserve mes préférences personnelles et ma configuration MCP.
```

**Dans Claude avec import ZIP :** télécharge le [ZIP preview.34](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.34/linkedin-post-compare-top.zip) une fois cette version publiée puis importe l'archive complète dans la gestion des skills. Elle contient `SKILL.md` avec trois références (processus, profil, personnalisation) et son script de workflow. Les versions publiées après la preview.33 vérifient elles-mêmes les mises à jour (une fois toutes les 48 heures au plus, rien n'est remplacé sans ton accord) : installe l'une d'elles une fois à la main puis le skill te propose les suivantes.

<a id="use"></a>
## Utiliser le skill

```text
Utilise linkedin-post-compare-top sur le post [postId].
Comparé à mes meilleurs posts du même type, il en est où ?
```

**Ce que tu obtiens :** d'abord la famille du brouillon en 4 lignes (sujet, forme, mécanisme d'ouverture, posture), chacune avec la ligne citée. Puis deux tableaux.

La famille de référence, une ligne par post publié :

| Colonne | Ce qu'elle dit |
| --- | --- |
| Post | Le début de sa première ligne |
| Impressions | Le chiffre réel lu dans BarakaSocial, avec un signal s'il date de plus de 7 jours |
| Date | Sa date de publication |
| Ce que fait son ouverture | Un chiffre, une phrase dite, une scène, un contraste… |
| Proche par | Le sujet ou la forme |

Les ingrédients de tes meilleurs posts, une ligne par ligne confirmée de ton playbook :

| Colonne | Ce qu'elle dit |
| --- | --- |
| Ingrédient | La ligne confirmée du playbook |
| Meilleurs / moins bons | Ses taux dans le playbook |
| Dans ce post | ✅ présent, ❌ absent, ⚠️ partiel |
| Ligne citée | La ligne du brouillon concernée |

Puis un verdict en une phrase et une seule correction prioritaire. Il cherche d'abord la plus petite correction sans nouveau fait (souvent remonter ta meilleure phrase en ouverture ou supprimer un passage qui répète). Il montre la version corrigée seulement si elle n'invente rien. Si la vraie correction demande un fait que ton brouillon n'a pas (une scène vécue, une réplique, un chiffre), il te pose la question exacte au lieu d'écrire.

**Les règles qu'il suit :**

- Il lit seulement le post que tu nommes et tes posts publiés avec leurs statistiques, pour cette comparaison. Rien d'autre.
- Une statistique est une observation, jamais une cause.
- Seules les lignes confirmées de ton playbook comptent comme ingrédients. Les hypothèses restent des pistes.
- Aucune prédiction de portée ni de score. Une fourchette éventuelle est ton écart habituel, jamais une prévision.
- Rien d'inventé : aucun fait, aucun chiffre, aucune réplique ni aucune scène. Toute inférence est marquée comme telle.
- La version corrigée respecte ta voix et ce que tu évites, notés dans ton profil.
- Ton brouillon programmé part dans les 48 heures : il te le signale en tête.
- Rien n'est écrit dans ton compte.

**Étape suivante :** la fin du message écrit les suites possibles, numérotées, la recommandée en premier : appliquer la correction avec Post Writer (qui met à jour le post seulement après ton oui), donner le fait manquant, lancer l'analyse officielle avec Post Analyzer ou arrêter. Réponds par un numéro ou tes mots ; « go » ouvre la carte de choix. Aucune autre action n'est acceptée : ce skill n'enregistre ni ne programme rien lui-même.

**Où tu en es :** chaque réponse commence par la ligne d'étape suivie du fil du parcours (✓ fait, – sauté, ● en cours, ○ à venir).

<a id="examples"></a>
## Demandes à copier

### Un brouillon enregistré

```text
Utilise linkedin-post-compare-top sur le post [postId].
```

### Un texte collé

```text
Utilise linkedin-post-compare-top.
Voici mon brouillon : [texte]. Compare-le à mes meilleurs posts du même type.
```

[Lire les instructions du skill](SKILL.md) · [Retour au catalogue](../../README.fr.md)
