# LinkedIn Angle Finder

**Angèle · Angles**, la chercheuse d'angles de ton [équipe éditoriale](../../README.fr.md#ton-équipe-éditoriale).

[← Tous les skills](../../README.fr.md) · [English](README.md)

Tu as déjà la matière (une actu, des notes, une histoire, un brouillon, un sujet choisi). Angle Finder la tourne dans tous les sens et te montre les 5 à 6 posts vraiment différents qu'elle contient, avant que quoi que ce soit soit écrit. Il te montre aussi jusqu'à 3 angles forts à débloquer : il ne leur manque qu'un fait, qu'il te demande.

**Prérequis :** ta matière. Aucun compte BarakaSocial nécessaire. Fonctionne au mieux avec un profil rempli par [Onboarding](../linkedin-onboarding/README.fr.md) (qui je suis, cible, tes positions). [Post Writer](../linkedin-post-writer/README.fr.md) l'appelle de lui-même pour un nouveau post sans angle choisi : installe les deux.

[Installer](#install) · [Utiliser](#use) · [Exemples à copier](#examples)

<a id="install"></a>
## Installer ce skill

**Dans Claude Code ou Codex**, copie cette demande dans une conversation :

```text
Installe linkedin-angle-finder dans mes skills personnels pour ce client.
Dépôt : https://github.com/kconde2/barakasocial-linkedin-claude-skills
Dossier : skills/linkedin-angle-finder
Utilise la version du dépôt et copie SKILL.md avec tous les dossiers references/ et scripts/.
Lis les instructions avant l'installation. Si ce skill existe déjà,
compare son origine et son contenu avant de le remplacer.
Conserve mes préférences personnelles et ma configuration MCP.
```

**Dans Claude avec import ZIP :** télécharge le [ZIP preview.34](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.34/linkedin-angle-finder.zip) une fois cette version publiée puis importe l'archive complète dans la gestion des skills. Elle contient `SKILL.md` avec quatre références (processus, profil, personnalisation, leviers) et son script de workflow. Les versions publiées après la preview.33 vérifient elles-mêmes les mises à jour (une fois toutes les 48 heures au plus, rien n'est remplacé sans ton accord) : installe l'une d'elles une fois à la main puis le skill te propose les suivantes.

<a id="use"></a>
## Utiliser le skill

```text
Utilise linkedin-angle-finder.
Voici ma matière : [actu avec sa source, notes ou histoire]. Trouve les angles avant que j'écrive.
```

**Ce qu'est un angle.** Ce dont parle vraiment le post : la discussion qu'il ouvre et la chute sur laquelle il finit. Deux angles sont différents seulement si le post ouvrirait une autre discussion et finirait sur une autre chute. Raconter le même point en blague, en dialogue ou en chronologie n'est pas un autre angle : c'est la forme et la voix, choisies ensuite par Post Writer.

**Ce que tu obtiens :** deux tableaux. D'abord les angles possibles, que ta matière soutient, une ligne par angle :

| Colonne | Ce qu'elle dit |
| --- | --- |
| Angle | Son nom court |
| De quoi parle vraiment le post | Une phrase |
| Émotion visée | Rire, reconnaissance, fierté, colère, compassion, curiosité, surprise ou une autre émotion forte du [catalogue de leviers](references/leviers.md) ; avec le fait de ta matière dont elle vient |
| Question ouverte | Ce que le lecteur comprend tout de suite mais ne voit résolu qu'à la chute (ce qui le fait lire jusqu'au bout) |
| Action du lecteur | Partager, commenter ou contredire ; avec ce que pourrait dire le commentaire |
| Risque ou fait manquant | Par exemple ta propre scène vécue ou ta position sur le débat ; `plus fort avec : <fait>` quand un fait en plus le renforcerait |

Dessous, les angles à débloquer (3 au maximum) : forts mais il manque un fait précis. Pour chacun : l'angle, de quoi parlerait vraiment le post, l'émotion visée, le fait manquant posé comme une question exacte et d'où il viendrait (toi ou une source externe). Un angle à débloquer n'est jamais écrit tant que le fait manque. Un angle dont le fait ne peut venir de personne (ce qu'un tiers a ressenti ou pensé) n'est pas affiché. Un angle à débloquer qui ouvre la même discussion qu'un angle possible n'est pas ajouté : il devient la mention « plus fort avec » de cet angle.

Puis un angle recommandé avec sa raison en une ligne. Tu choisis avec les boutons de question natifs de ton client : un angle possible, un angle à débloquer, d'autres angles, ton propre angle ou arrêter. Si tu choisis un angle à débloquer, il te pose la question du fait manquant, attend ta réponse puis continue : l'angle devient alors un angle possible. Choisir n'est pas demander d'écrire.

**Exemple (synthétique).** Actu : une comptable d'un petit cabinet passe à 4 jours payés 5 ; son patron dit qu'une part des gains de l'IA doit revenir aux salariés. Six angles distincts : ce que facture un freelance quand l'IA le fait livrer plus vite ; pourquoi seuls 5 salariés sur 20 profitent du temps libéré ; le salarié mieux loti que le freelance ; le freelance qui n'attend personne (moins de jours si chaque jour vaut plus) ; le temps qu'on remplit dès qu'on le gagne ; à valider : le gain appartient au client.

**Les règles qu'il suit :**

- L'émotion vient d'un fait, d'une scène, d'un chiffre ou d'une phrase dite dans ta matière. Jamais d'indignation ni d'ennemi inventés.
- Chaque fait garde sa provenance : sourcé (avec sa référence), vécu par toi, ta position ou une inférence marquée comme telle. Aucune scène, aucun chiffre, aucune citation inventés.
- Une prise de position que tu n'as pas confirmée est marquée « à valider » et n'est jamais écrite comme ton avis.
- Compris en 1 seconde n'est pas résolu en 1 seconde : aucune formule ambiguë (« au même prix » peut vouloir dire le prix par jour ou le total) et la question ouverte reste ouverte jusqu'à la chute. Les deux ne se prouvent que sur le texte écrit : l'angle les rend possibles.
- Moins de 5 angles quand ta matière en soutient honnêtement moins, jamais de remplissage.
- Ta matière passe dans chaque famille du [catalogue de leviers](references/leviers.md) (émotion forte, curiosité, surprise, pertinence, valeur, preuve, identité, conflit ou opinion). Un levier qui raconte seulement le même point autrement n'est pas un angle.
- Ton playbook d'écriture privé (`~/.config/barakasocial/writing-playbook.md`) est lu sans être modifié, pour préférer les mécanismes qui marchent pour toi. Ses avertissements l'emportent sur le catalogue de leviers.
- Rien n'est écrit, enregistré, programmé ni publié.

**Étape suivante :** appelé par Post Writer, il rend l'angle choisi et Post Writer continue avec l'histoire et la forme. Utilisé directement, il propose d'écrire cet angle avec Post Writer (ou Post Writer Sales pour un angle de vente), de choisir un autre angle ou de trouver d'autres sujets avec Topic Finder, la recommandée en premier puis attend ton choix.

<a id="examples"></a>
## Demandes à copier

### À partir d'une actu

```text
Utilise linkedin-angle-finder.
Actu : [article ou résumé, avec sa source et sa date].
Donne-moi les différents angles, pas différentes façons de raconter le même.
```

### À partir de mon brouillon

```text
Utilise linkedin-angle-finder.
Voici mon brouillon : [brouillon]. Sur quel angle est-il vraiment et quels autres angles ma matière contient-elle ?
```

[Lire les instructions du skill](SKILL.md) · [Retour au catalogue](../../README.fr.md)
