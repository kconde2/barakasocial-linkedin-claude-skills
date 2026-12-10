# LinkedIn Performance Review

**Anaïs · Analyste**, l'analyste des résultats de ton [équipe éditoriale](../../README.fr.md#ton-équipe-éditoriale).

[Catalogue](../../README.md) · [Français](README.fr.md) · [English](README.md)

Comparer tes meilleurs et tes moins bons posts récents, images comprises, trouver ce qui a fait la différence et mettre à jour ton playbook visuel privé.

<a id="install"></a>
## Installation

```text
Installe linkedin-performance-review
Repository: https://github.com/kconde2/barakasocial-linkedin-claude-skills
Folders: skills/linkedin-performance-review
Copy the complete folder.
Compare existing installations before replacing them. Preserve personal preferences.
```

[ZIP preview.33](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.33/linkedin-performance-review.zip)

Fonctionne avec [Image Finder](../linkedin-image-finder/README.fr.md) qui lit le playbook.

## Utilisation

```text
Utilise linkedin-performance-review. Qu'est-ce qui a marché dans mes posts des 30 derniers jours ?
```

Compte BarakaSocial nécessaire, avec le connecteur MCP. Lecture seule sur ton compte. Seuls les posts avec au moins 7 jours de statistiques sont comparés. Les changements proposés au playbook sont écrits seulement après ton accord, dans `~/.config/barakasocial/visual-playbook.md`. Les versions publiées après la preview.33 vérifient elles-mêmes les mises à jour (une fois toutes les 48 heures au plus, rien n'est remplacé sans ton accord) : installe l'une d'elles une fois à la main puis le skill te propose les suivantes.

**Étape suivante :** À la fin de chaque exécution, le skill propose en une question les étapes suivantes possibles du processus BarakaSocial (prochain sujet ou nouveau post avec les playbooks mis à jour), la recommandée en premier, puis attend ton choix. Ce skill n'enregistre rien lui-même.
