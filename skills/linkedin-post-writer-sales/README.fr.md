# LinkedIn Post Writer Sales

**Vincent · Rédacteur - Vente** écrit les posts de vente de ton [équipe éditoriale](../../README.fr.md#ton-équipe-éditoriale).

[← Tous les skills](../../README.fr.md) · [English](README.md)

Écris un post qui vend ton offre sans ressembler à une publicité : une histoire vraie dans laquelle ton lecteur se reconnaît, le changement qu'elle a produit, des preuves vraies puis ton offre avec son prix et son lien.

**Prérequis :** ton offre (nom, prix, lien) et au moins une histoire ou un résultat vrai. Aucun compte BarakaSocial nécessaire. Fonctionne au mieux avec [Post Writer](../linkedin-post-writer/README.fr.md) qui lui confie les posts de vente et avec un profil rempli par [Onboarding](../linkedin-onboarding/README.fr.md) (cible, preuves, offre).

[Installer](#install) · [Utiliser](#use) · [Exemples à copier](#examples)

<a id="install"></a>
## Installer ce skill

**Dans Claude Code ou Codex**, copie cette demande dans une conversation :

```text
Installe linkedin-post-writer-sales dans mes skills personnels pour ce client.
Dépôt : https://github.com/kconde2/barakasocial-linkedin-claude-skills
Dossier : skills/linkedin-post-writer-sales
Utilise la version du dépôt et copie SKILL.md avec tout le dossier references/.
Lis les instructions avant l'installation. Si ce skill existe déjà,
compare son origine et son contenu avant de le remplacer.
Conserve mes préférences personnelles et ma configuration MCP.
```

**Dans Claude avec import ZIP :** télécharge le [ZIP preview.34](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.34/linkedin-post-writer-sales.zip) une fois cette version publiée puis importe l'archive complète dans la gestion des skills. Elle contient `SKILL.md` avec quatre références (processus, profil, personnalisation, voix). Les versions publiées après la preview.33 vérifient elles-mêmes les mises à jour (une fois toutes les 48 heures au plus, rien n'est remplacé sans ton accord) : installe l'une d'elles une fois à la main puis le skill te propose les suivantes.

<a id="use"></a>
## Utiliser le skill

```text
Utilise linkedin-post-writer-sales.
Écris un post de vente pour mon offre d'accompagnement. Prends ma cible, mes preuves et mon offre dans mon profil.
```

**Les 5 temps de tout post de vente :**

| Temps | Ce qu'il fait |
| --- | --- |
| 1. Histoire humaine en tension | Une personne réelle (toi, un client ou un pair qui a donné son accord) dans un moment difficile que ton lecteur vit aussi : « c'est moi » |
| 2. Le pourquoi | Pourquoi tu le racontes et ce que ça coûtait vraiment : argent, temps, famille, risque |
| 3. Le déclic et la transformation | Ce qui a changé, en avant / après que le lecteur peut visualiser |
| 4. La preuve | Uniquement des résultats vrais avec leur source, les chiffres douteux sont vérifiés avec toi. Les avis publics sur ton offre peuvent être cités mot pour mot depuis une page vérifiée pendant la session (prénom par défaut, coupe marquée « […] », jamais reformulés), signalés quand l'avis porte sur un autre produit |
| 5. L'offre | Ce que tu as construit pour ce problème, son prix et son lien |

Dans tous les types, une vraie personne agit, l'histoire vécue se raconte comme si elle se passait maintenant (passé composé ou présent de narration, jamais plus-que-parfait ni passé simple) et le lecteur peut être mis en situation sans recevoir de conseil abstrait (sauf le type Calcul). La fiche nomme l'émotion que le lecteur doit ressentir et qui ou quoi se tient en face : une version qui ne fait qu'expliquer, lister ou rassurer est signalée plate et pas prête. L'émotion ne sauve pas un post sur ton propre outil ou avec un lien : le skill te le dit une fois.

**Avant l'histoire : fiche d'offre, angle et type.** Le skill part d'une fiche de ton offre, remplie une fois puis réutilisée (promesse, de → vers, pour qui et pour qui pas, mécanisme, prix et lien, problèmes, objections et croyances derrière, déclencheurs, désirs, preuves sociales avec leur source, chiffres d'usage, mots des clients, alternatives, réduction du risque, coulisses, nouveautés). Il te dit quels types de posts un bloc manquant bloque. Il préremplit ce que ton site, tes posts ou ton playbook disent déjà (marqué déduit, avec la source), demande seulement le reste et te fait trancher les contradictions (deux prix, deux promesses) avant d'écrire. Chaque post vend ensuite à partir d'UN élément de la fiche, son angle (un problème, une objection, un déclencheur, un désir ou une preuve, jamais repris dans une série) et d'un des 9 types, demandés ensemble :

| Type | Angle adapté |
| --- | --- |
| Histoire humaine / transformation | déclencheur, désir |
| Problème, agitation, solution | problème |
| Calcul / retour sur investissement | objection sur le prix, problème |
| Cas client | preuve |
| Coulisses | preuve, objection de confiance |
| Démonstration | désir |
| Objection | objection |
| À contre-courant | croyance derrière une objection |
| Annonce | seulement pour une vraie nouveauté |

Chaque type garde les 5 temps comme colonne vertébrale et finit par l'offre, son prix et son lien.

**La collecte de la matière.** Une fois l'histoire choisie, le skill demande ce qui manque temps par temps en un seul appel (5 questions au plus), chaque bloc prérempli avec ce qu'il sait déjà. Tu peux cocher plusieurs réponses et ajouter la tienne. Quand deux réponses se contredisent, il te demande laquelle tient au lieu de choisir.

**Ce que tu obtiens :** 2 ou 3 histoires humaines que ta matière appuie, dans un tableau (personne, tension, transformation, preuve, à confirmer). Tu en choisis une. Puis 2 ou 3 formes pour la raconter (chronologie, avant / après en blocs, chiffre qui tombe, dialogue...). Tu en choisis une. Puis 3 versions dans des voix différentes côte à côte, prêtes à copier, avec la liste des faits encore à confirmer. Avant que tu voies quoi que ce soit, un relecteur relit les versions : les lignes que tu as écrites ou validées lui sont passées et il ne demande jamais de les changer pour le style ou le ton, seulement pour un problème factuel.

Aucune personne, aucun résultat, aucun prix ni aucun lien inventé : quand le prix ou le lien de ton offre manque, le skill le demande. Le lien va dans le post par défaut ou dans le premier commentaire si tu préfères. Le skill te dit une fois qu'un lien externe peut réduire la portée et qu'un post de vente se juge en inscriptions plutôt qu'en impressions. Si tu en as un, ton playbook d'écriture privé (`~/.config/barakasocial/writing-playbook.md`) est lu pour savoir ce qui vend chez toi. Pour une série, il écrit un post à la fois et varie les histoires et les preuves.

**Fin de l'écriture :** d'abord l'enregistrement des versions en brouillons BarakaSocial (toutes pour les comparer plus tard, seulement la choisie ou aucune, sans date) puis la question de l'image : non s'arrête là, oui lance Image Finder sur la version choisie et joint l'image contrôlée à son brouillon après ta confirmation. Les campagnes et les dates restent de ton côté.

**Étape suivante :** à la fin, le skill propose en une question une image (Image Finder), l'analyse officielle (Post Analyzer), l'enregistrement en brouillon dans BarakaSocial (seulement avec ton accord explicite, sans date) ou le post de vente suivant, la recommandée en premier. Rien n'est jamais programmé ni publié.

<a id="examples"></a>
## Demandes prêtes à copier

### À partir de ton histoire

```text
Utilise linkedin-post-writer-sales.
Mon offre : [nom], [prix], [lien]. Mon histoire : [le moment difficile, ce qu'il coûtait, ce qui a changé, les résultats avec leur source].
Propose d'abord les histoires humaines. N'invente aucun chiffre.
```

### Vérifier un post de vente déjà écrit

```text
Utilise linkedin-post-writer-sales.
Vérifie ce post de vente avec les 5 temps. Ne le réécris pas encore :
[post]
```

[Lire les instructions du skill](SKILL.md) · [Retour au catalogue](../../README.fr.md)
