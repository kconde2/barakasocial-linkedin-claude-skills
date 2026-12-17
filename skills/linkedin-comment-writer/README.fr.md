# LinkedIn Comment Writer

**Côme · Commentaires**, le community manager de ton [équipe éditoriale](../../README.fr.md#ton-équipe-éditoriale).

[← Tous les skills](../../README.fr.md) · [English](README.md)

Écris le premier commentaire sous ton propre post : ce que le post ne dit pas ou une courte histoire vraie, drôle ou racontée sérieusement. Un seul commentaire prêt à copier, retravaillé jusqu'à ce qu'il te plaise.

**Prérequis :** le post (son texte ou son identifiant BarakaSocial quand le connecteur est disponible) et, si tu en as un, un souvenir vrai qui s'y rattache. Aucun compte BarakaSocial nécessaire ; avec le connecteur, le commentaire peut être enregistré comme premier commentaire du post. Fonctionne au mieux avec un profil rempli par [Onboarding](../linkedin-onboarding/README.fr.md) (qui je suis, cible, voix).

[Installer](#install) · [Utiliser](#use) · [Exemples à copier](#examples)

<a id="install"></a>
## Installer ce skill

**Dans Claude Code ou Codex**, copie cette demande dans une conversation :

```text
Installe linkedin-comment-writer dans mes skills personnels pour ce client.
Dépôt : https://github.com/kconde2/barakasocial-linkedin-claude-skills
Dossier : skills/linkedin-comment-writer
Utilise la version du dépôt et copie SKILL.md avec tout le dossier references/.
Lis les instructions avant l'installation. Si ce skill existe déjà,
compare son origine et son contenu avant de le remplacer.
Conserve mes préférences personnelles et ma configuration MCP.
```

**Dans Claude avec import ZIP :** télécharge le [ZIP preview.34](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.34/linkedin-comment-writer.zip) puis importe l'archive complète dans la gestion des skills. Elle contient `SKILL.md` avec trois références (processus, profil, personnalisation). Les versions publiées après la preview.33 vérifient elles-mêmes les mises à jour (une fois toutes les 48 heures au plus, rien n'est remplacé sans ton accord) : installe l'une d'elles une fois à la main puis le skill te propose les suivantes.

<a id="use"></a>
## Utiliser le skill

```text
Utilise linkedin-comment-writer.
Écris le premier commentaire de ce post : [post]
```

**Trois parcours :**

| Parcours | État |
| --- | --- |
| Premier commentaire sous ton propre post (par défaut) | Disponible |
| Commentaire supplémentaire sous ton propre post | Une suite, une précision ou une source. À copier ou à gérer avec BarakaSocial |
| Réponse au commentaire de quelqu'un | Disponible : tu colles le commentaire, le skill détecte son type (question, accord, nuance, blague, critique hostile) et te le fait confirmer. À copier, jamais enregistrée |

Sans parcours précisé, le skill demande d'abord « Que veux-tu faire ? ».

**Les 5 étapes du premier commentaire :**

| Étape | Ce qu'elle fait |
| --- | --- |
| 1. Lire le post | Le texte que tu fournis ou le post BarakaSocial (image comprise). Il note ce que le post laisse de côté et s'il annonce un lien « en commentaire » : ce lien devient alors obligatoire, demandé s'il manque, jamais inventé |
| 2. Une seule question | L'angle (ce que le post ne dit pas, conseillé ; une histoire drôle au ton drôle ; une histoire drôle racontée sérieusement) et, en option, un souvenir vrai qui colle. Sans souvenir, le commentaire reste une observation |
| 3. Écrire un commentaire | 1 à 5 lignes courtes dans ta voix, affichées dans une carte avec un bouton Copier (Hermes) ou dans un bloc de code `text` (terminaux) |
| 4. Il te plaît ? | Demandé dans la conversation une fois le commentaire affiché. « Ajuster » change seulement ce que tu nommes et réaffiche le commentaire entier, jusqu'à ce qu'il te plaise |
| 5. Enregistrer (facultatif) | Comme premier commentaire du post dans BarakaSocial, seulement avec ton accord explicite, puis vérifié. Jamais publié |

**Exemple (fictif).** Le post : un développeur freelance raconte qu'un projet client a été livré deux jours en avance grâce à une simple check-list. Angle choisi : ce que le post ne dit pas. Matière : « non, reste sur une observation ». Le commentaire ajoute ce que le post laisse de côté (la check-list est née d'une échéance ratée et tient sur un post-it) en trois lignes courtes, sans « super post » ni résumé. L'auteur répond « Ajuster : plus court », reçoit le commentaire entier en deux lignes puis « Oui, c'est ça ».

**Règles suivies :**

- Un commentaire, une idée. Il prolonge le post sans le résumer, sans remercier les lecteurs ni dire « super post ».
- Une histoire n'est racontée qu'à partir de ta matière vraie, comme si elle se passait maintenant (passé composé ou présent de narration, jamais plus-que-parfait ni passé simple). Sans matière : une observation, jamais une anecdote inventée.
- Il fait ressentir une chose au lecteur (se reconnaître, rire, être surpris) : un commentaire qui ne fait qu'expliquer ou rassurer est signalé plat.
- Le relecteur ne demande jamais de changer pour le style ou le ton les lignes que tu as écrites ou validées, seulement pour un problème factuel.
- Une histoire sérieuse n'est jamais racontée sur un ton moqueur.
- Le lien annoncé va sur sa propre ligne. Aucun autre lien, pas de hashtag ni d'appel à commenter.
- Aucun souvenir, personne, citation, chiffre ni résultat inventé. Le skill ne publie jamais le post lui-même.

**Avec le connecteur compatible :** avant publication, le premier commentaire reste un simple enregistrement dans le post avec ton accord. Pour les commentaires supplémentaires de ton profil personnel, le skill liste les commentaires gérés avant de rédiger. Tu peux modifier un commentaire en attente, déplacer son envoi ou l'annuler sans réécriture. Une annulation ne supprime rien sur LinkedIn.

Avant publication, choisis un délai de 1 à 20 160 minutes après la publication réelle. Après publication, choisis l'envoi immédiat ou une date future avec fuseau horaire. Pour chaque action, vérifie le profil, le post, l'action, le texte exact et l'horaire. Il faut un accord distinct dans les 10 minutes suivant cet aperçu. Le skill relit ensuite la liste sans relancer en cas de doute. Tu peux toujours copier ou arrêter, même sans connecteur.

<a id="examples"></a>
## Demandes à copier

### Ce que le post ne dit pas

```text
Utilise linkedin-comment-writer.
Premier commentaire pour ce post : [post]
Ajoute ce que le post ne dit pas. N'invente aucun souvenir.
```

### Une histoire vraie

```text
Utilise linkedin-comment-writer.
Premier commentaire pour mon post BarakaSocial [identifiant ou titre].
Une histoire drôle racontée sérieusement. Ce qui s'est passé : [quand, qui, quoi].
```

[Lire les instructions du skill](SKILL.md) · [Retour au catalogue](../../README.fr.md)
