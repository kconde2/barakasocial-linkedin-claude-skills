# LinkedIn Onboarding

**Alice · Accueil**, l'accueil de ton [équipe éditoriale](../../README.fr.md#ton-équipe-éditoriale), qui apprend à te connaître.

[← Tous les skills](../../README.fr.md) · [English](README.md)

Dis aux skills qui tu es, pour qui tu écris, ce que tu peux prouver et ce que tu vends, une section à la fois. Tu t'arrêtes quand tu veux et tu reprends plus tard.

**Prérequis :** aucun. Aucun compte BarakaSocial nécessaire (avec le connecteur, tes posts publiés peuvent pré-remplir les réponses, seulement si tu es d'accord).

[Installer](#install) · [Utiliser](#use) · [Exemples à copier](#examples)

<a id="install"></a>
## Installer ce skill

**Dans Claude Code ou Codex**, copie cette demande dans une conversation :

```text
Installe linkedin-onboarding dans mes skills personnels pour ce client.
Dépôt : https://github.com/kconde2/barakasocial-linkedin-claude-skills
Dossier : skills/linkedin-onboarding
Utilise la version du dépôt et copie SKILL.md avec tout le dossier references/.
Lis les instructions avant l'installation. Si ce skill existe déjà,
compare son origine et son contenu avant de le remplacer.
Conserve mes préférences personnelles et ma configuration MCP.
```

**Dans Claude avec import ZIP :** télécharge le [ZIP preview.33](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.33/linkedin-onboarding.zip) une fois cette version publiée puis importe l'archive complète dans la gestion des skills. Elle contient `SKILL.md` avec trois références communes. Les versions publiées après la preview.33 vérifient elles-mêmes les mises à jour (une fois toutes les 48 heures au plus, rien n'est remplacé sans ton accord) : installe l'une d'elles une fois à la main puis le skill te propose les suivantes.

<a id="use"></a>
## Utiliser le skill

```text
Utilise linkedin-onboarding.
Configure mon profil. Commence par ce dont mon objectif a le plus besoin.
```

**Les cinq sections :**

| Section | Ce qu'elle contient | Nécessaire pour |
| --- | --- | --- |
| Qui je suis | Métier, posture, voix, ce que tu refuses | Tous les objectifs |
| Ma cible | Qui précisément (rôle, taille d'entreprise), leurs enjeux (argent, temps, risques), leurs situations et leurs questions | Créer la confiance, démontrer l'expertise, générer des opportunités |
| Mes preuves | Missions, chiffres et résultats, chacun avec sa source | Démontrer l'expertise, générer des opportunités |
| Mon offre | Ce que tu vends, à qui, quel problème ça résout | Générer des opportunités (posts de vente ciblés) |
| Mes références | Auteurs dont tu empruntes la mécanique, jamais la persona | Facultative |

**Ce que tu obtiens :** l'endroit où tu t'étais arrêté puis la section à remplir en premier pour ton objectif (être découvert, créer la confiance, démontrer l'expertise, générer des opportunités). Chaque section prend 3 questions au plus avec des réponses proposées, déjà pré-remplies quand le skill peut les trouver (ton profil, tes playbooks, tes posts publiés si tu l'autorises), chacune marquée comme hypothèse avec sa source. Tu valides, tu modifies ou tu passes. Rien n'est écrit avant ton accord et aucun fait n'est inventé : une preuve sans source n'est pas enregistrée.

Le profil est enregistré en privé dans `~/.config/barakasocial/editorial-profile.json` (ou le chemin de ton choix) et lu par tous les skills d'écriture.

**Au fil de l'eau :** tu n'as jamais besoin de faire tout l'onboarding d'abord. Quand un autre skill (Topic Finder, Post Writer...) a besoin d'une section manquante, il propose de la remplir sur place dans la conversation, en 3 questions au plus, puis reprend la tâche là où elle s'était arrêtée. Tu peux aussi répondre « continuer sans » : le skill continue et te dit ce qui sera plus faible.

**Étape suivante :** à la fin d'une session complète, le skill propose en une question une autre section manquante, trouver un sujet ou écrire un post, la recommandée en premier, puis attend ton choix.

<a id="examples"></a>
## Demandes prêtes à copier

### Une seule section

```text
Utilise linkedin-onboarding.
Remplis seulement la section « Mes preuves ». Pré-remplis à partir de mes posts publiés et montre-moi les sources.
```

### Reprendre

```text
Utilise linkedin-onboarding.
Où est-ce que je m'étais arrêté ? Continue avec la prochaine section manquante.
```

[Lire les instructions du skill](SKILL.md) · [Retour au catalogue](../../README.fr.md)
