# LinkedIn Post Writer

> **Découverte** : Le skill part de ce que tu apportes, même sans idée. Si ton intention est claire, il la reprend. Si toi seul peux la préciser, il te pose une question liée à ta situation. Le brief interne contient le sujet et l'intention ainsi que les faits et ton point de vue quand ils sont connus. Si tu demandes un texte, tu obtiens un seul post par défaut. Les variantes et le parcours guidé restent disponibles sur demande. Aucun enregistrement ni transfert sans accord.

**Rémi · Rédacteur**, le rédacteur de ton [équipe éditoriale](../../README.fr.md#ton-équipe-éditoriale).

[← Tous les skills](../../README.fr.md) · [English](README.md)

Transforme tes notes ou ton brouillon en post LinkedIn complet en gardant tes faits et ta voix.

**Prérequis :** un sujet, des notes ou un brouillon. Aucun compte BarakaSocial nécessaire.

[Installer](#install) · [Utiliser](#use) · [Exemples à copier](#examples) · [Personnaliser](#personalize)

<a id="install"></a>
## Installer ce skill

**Dans Claude Code ou Codex**, copie cette demande dans une conversation :

```text
Installe linkedin-post-writer dans mes skills personnels pour ce client.
Dépôt : https://github.com/kconde2/barakasocial-linkedin-claude-skills
Dossier : skills/linkedin-post-writer
Utilise la version du dépôt et copie SKILL.md avec tout le dossier references/.
Lis les instructions avant l'installation. Si ce skill existe déjà,
compare son origine et son contenu avant de le remplacer.
Conserve mes préférences personnelles et ma configuration MCP.
```

**Dans Claude avec import ZIP :** télécharge le [ZIP preview.39](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.39/linkedin-post-writer.zip) puis importe l'archive complète dans la gestion des skills. Elle contient `SKILL.md`, ses références (dont les catalogues des formes et des voix) et le script de mise à jour. [Options d'installation](../../docs/guide.fr.md).

[Voir les options d'installation et de mise à jour](../../docs/guide.fr.md)

<a id="use"></a>
## Utiliser le skill

Après installation, copie cet exemple en remplaçant la matière par la tienne :

```text
Utilise linkedin-post-writer.
Rédige un seul post : un client valide ma maquette puis demande 2 écrans supplémentaires. Je propose un devis séparé. Garde un ton direct et n'invente pas le résultat.
```

**Ce que tu obtiens :** Un post ou des variantes cohérentes selon ta demande. Pour un nouveau post sans angle choisi, il demande d'abord à [Angle Finder](../linkedin-angle-finder/README.fr.md) 5 à 6 angles vraiment différents dans ta matière (chacun ouvre sa propre discussion), tu en choisis un puis il trouve l'histoire et la forme de cet angle. Post Writer garde ta voix et te propose une structure à partir des faits que tu donnes. Il peut te proposer deux dialogues de suite si l'échange fait passer l'idée, sans inventer de répliques. Chaque bloc doit se comprendre à la première lecture sans retarder la réponse. Raconter une histoire, c'est dire directement ce qui se passe. La dernière action peut suffire. Une accroche choisie est conservée. La matière essentielle manquante est signalée plutôt qu'inventée. Le skill cherche aussi le pourquoi du post (une scène que tu as vue ou vécue) : s'il ne le trouve pas, il te pose une question facultative, le note dans la fiche, le dit ou le laisse deviner selon le post et n'en fait jamais ton produit. Quand ta matière contient un fait vécu, il raconte l'action comme si elle se passait maintenant, au passé composé ou au présent de narration (« J'ai commenté le post d'un prospect. Il a répondu. On a continué en message. »), jamais au plus-que-parfait ni au passé simple, puis tire la leçon au présent, fait agir une vraie personne et évite le conseil abstrait au lecteur. La fiche nomme l'émotion que le lecteur doit ressentir et qui ou quoi se tient en face : un post qui ne fait qu'expliquer, lister ou rassurer est signalé plat et pas prêt, sans inventer de fait ni de sentiment. Avant que tu voies quoi que ce soit, un relecteur relit les versions : les lignes que tu as écrites ou validées lui sont passées et il ne demande jamais de les changer pour le style ou le ton, seulement pour un problème factuel.

Le skill répond dans la langue demandée. Il ne publie jamais de post.

**Étape suivante :** Colle un post déjà écrit sans demander de réécriture : tu obtiens d'abord un verdict en tableau (faits, qui parle, quelqu'un en face, chute, phrase à emporter, lien ou promo). Rien n'est réécrit sans ton accord. À la fin de chaque exécution, le skill propose en une question les étapes suivantes possibles du processus BarakaSocial (image, phrase à emporter, analyse officielle, enregistrement en brouillon), la recommandée en premier, puis attend ton choix. L'enregistrement d'un brouillon dans BarakaSocial se fait seulement avec ton accord explicite. Rien n'est jamais programmé ni publié.

<a id="examples"></a>
## Demandes prêtes à copier

Ces demandes sont à coller dans la conversation après installation. Remplace les éléments entre crochets par tes informations. Ce ne sont pas des commandes de terminal.

### Rédiger un seul post

```text
Utilise linkedin-post-writer.
Rédige un seul post pour [public] à partir de ces notes :
[notes]
Ton : [ton]. N'invente aucun fait. Si la matière est trop pauvre, explique ce qui manque.
```

### Comparer plusieurs versions

```text
Utilise linkedin-post-writer.
Propose 3 versions de ce post avec des angles distincts. Préserve les faits et ma voix. Utilise linkedin-hook-generator s'il est disponible puis choisis une accroche adaptée à chaque version :
[brouillon]
```

### Développer une accroche validée

```text
Utilise linkedin-post-writer.
Garde cette accroche : [accroche validée]. Écris un seul post à partir de cette matière :
[faits et notes]
Si la matière ne permet pas de tenir la promesse de l'accroche, signale-le.
```

### Rédiger un sujet choisi

```text
Utilise linkedin-post-writer. Rédige un seul post à partir du sujet que j'ai choisi avec linkedin-topic-finder.
Garde le public, l'intention, la réaction souhaitée et les faits du brief. Ne recommence pas la recherche de sujets.
```

Le writer reste utilisable sans Topic Finder. Un objectif de discussion ou d'enregistrement oriente le contenu sans imposer une question finale ou une promotion. Un post de vente ou d'opportunité (objectif opportunités, offre dans le brief ou demande explicite) est confié à [Post Writer Sales](../linkedin-post-writer-sales/README.fr.md) avec tout ce qui est déjà choisi. Si ce skill n'est pas installé, Post Writer le dit et propose de l'installer. Un post construit sur une image que tu as déjà (mème, capture, photo) suit le même chemin vers [Post Writer From Image](../linkedin-post-writer-from-image/README.fr.md) qui écrit un texte racontant ce que l'image ne montre pas.

<a id="personalize"></a>
## Personnaliser

Tu peux préciser ton public, ton ton et ce que tu veux éviter. Le skill demande uniquement ce qui manque. Cette étape est facultative.

> Personnalise ce skill pour les dirigeants de petites agences. Ton direct, humour léger et aucune question finale automatique. Garde ces choix dans cette conversation.

[Conserver des préférences partagées](../../docs/guide.fr.md#personnaliser-les-skills)

[Lire les instructions du skill](SKILL.md) · [Retour au catalogue](../../README.fr.md)
