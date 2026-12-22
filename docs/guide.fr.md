# Guide : installer, utiliser et personnaliser

[Accueil](../README.fr.md) · [English](guide.md)

## Installer dans Claude Code

Un dossier contenant `SKILL.md` peut être installé dans `~/.claude/skills/` pour un usage personnel ou `.claude/skills/` dans un projet. [Documentation officielle](https://code.claude.com/docs/en/skills).

Pour installer les sources actuelles des accroches, copie cette demande dans Claude Code. Remplace le nom du skill par `linkedin-topic-finder`, `linkedin-post-writer`, `linkedin-post-analyzer` ou `linkedin-profile-optimizer` pour installer un autre skill :

```text
Installe le skill linkedin-hook-generator du dépôt public
https://github.com/kconde2/barakasocial-linkedin-claude-skills
à partir de la branche main dans mes skills personnels.
Copie le dossier complet du skill, y compris references/.
Lis son SKILL.md avant l'installation. Si un skill du même nom existe déjà,
compare son origine et son contenu avant de le remplacer.
Ne modifie pas mes autres skills ni ma configuration MCP.
```

Avec Codex, tu peux demander la même installation en précisant tes skills Codex. L'emplacement et les outils de configuration dépendent du client.

Le chemin source est `skills/linkedin-hook-generator/SKILL.md`. Après installation, demande explicitement d'utiliser `linkedin-hook-generator` ou invoque `/linkedin-hook-generator` dans Claude Code.

## Installer dans Claude

Chaque ZIP contient `SKILL.md` avec trois références communes et le script de mise à jour. Les cinq skills sont en preview.39. Télécharge le skill souhaité :

- [linkedin-topic-finder](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.39/linkedin-topic-finder.zip)
- [linkedin-hook-generator](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.39/linkedin-hook-generator.zip)
- [linkedin-post-writer](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.39/linkedin-post-writer.zip)
- [linkedin-post-analyzer](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.39/linkedin-post-analyzer.zip)
- [linkedin-profile-optimizer](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.39/linkedin-profile-optimizer.zip)

Pour construire un ZIP depuis les sources, consulte le [guide de contribution](contributing.fr.md).

Quand tu disposes du ZIP souhaité, importe-le dans **Personnaliser / Customize > Skills**, via l'ajout d'un skill. Les capacités requises et les contrôles peuvent varier selon ton espace. [Procédure officielle](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

Coller les instructions dans une conversation permet de les essayer. Cela ne constitue pas une installation persistante dans tous les clients.

## Essayer

```text
Utilise linkedin-hook-generator.
Je m'adresse aux freelances. Mon sujet : un client ajoute des demandes
après la validation du devis. Mon idée : préciser le périmètre avant de commencer.
Propose des accroches sobres sans inventer de chiffres ni de résultats clients.
```

Par défaut, le skill compare trois accroches dans un tableau : l'ouverture, la raison de lire la suite et son avis éditorial. Il recommande ensuite une option. Tu peux demander un autre nombre ou format. Si ton accroche fonctionne déjà, il peut recommander de la conserver plutôt que de la remplacer sans raison. Il ne garantit pas une portée, un taux d'engagement ou une performance mesurée.

## Étape par étape : la ligne « Étape n/N »

La plupart des skills (tous sauf Topic Finder) suivent un workflow fixe. À chaque étape, l'assistant affiche une ligne comme `Étape 3/7 · choix` pour que tu saches où tu en es. Aux étapes qui te reviennent (un choix, l'enregistrement, l'association d'une image, l'étape suivante), il pose sa question et attend ta réponse : il ne choisit pas à ta place et un « oui » donné plus tôt ne vaut pas pour une question suivante. Pour revenir en arrière (d'autres histoires, une autre version, changer le texte avant d'enregistrer), dis-le simplement : l'assistant revient à cette étape et refait les suivantes. Les [diagrammes de chaque workflow](processus/flows/README.md) montrent les étapes de chaque mode.

## Comment ça fonctionne

| Tu fournis | Le skill travaille sur | Tu reçois |
| --- | --- | --- |
| Un post complet | L'ouverture existante et ce que le corps apporte réellement. | 3 accroches comparées et une recommandation, qui peut être de garder l'originale. |
| Des notes ou un sujet | La matière disponible, sans inventer d'histoire. | Des ouvertures adaptées et, si nécessaire, une question ciblée ou un élément à développer. |
| Un retour sur une option | L'accroche choisie, en conservant les faits. | Une retouche ciblée, sans réécrire tout le post. |

Il choisit des angles déjà présents dans ta matière : identification, contraste, conséquence, injustice, découverte, dilemme ou utilité pratique. Ce sont des possibilités, pas des cases à cocher pour chaque post.

Il privilégie une narration orale et active. En français, le présent de narration ou le passé composé servent la scène, tout en préservant la chronologie et les effets littéraires voulus. Les quantités s'écrivent en chiffres (2 appels, 6 mois). Les articles comme « un client » et les citations exactes sont préservés.

Aucun compte ni MCP n'est requis. Si tu demandes explicitement le contexte BarakaSocial, le skill utilise uniquement les outils de lecture disponibles et autorisés. Il signale les accès manquants. Il ne réécrit pas le corps, n'enregistre pas de brouillon et ne programme ni ne publie rien.

## Trouver des sujets ou préparer une campagne

[LinkedIn Topic Finder](../skills/linkedin-topic-finder/README.fr.md) part de ton intention, de ton public et de la matière disponible. Il peut aider à définir une direction si nécessaire, sans imposer un questionnaire à chaque demande.

```text
Utilise linkedin-topic-finder. Je parle aux dirigeants de petites agences.
Voici ma matière : [notes ou ressources]. Je veux que ce soit utile à enregistrer et à transmettre.
Propose 3 sujets concrets avec leur angle et les éléments qui les soutiennent. Ne rédige pas encore.
```

Il distingue objectif, bénéfice lecteur et réaction souhaitée. Ses pistes peuvent venir du vécu, d'observations attribuées, de questions, de ressources ou de recherches autorisées. Une scène illustrative reste signalée comme telle. Sans matière suffisante, il précise ce qu'il faut chercher au lieu d'inventer.

Pour une campagne, demande des sujets complémentaires autour de ton offre et de ton public. Aucun nombre de posts ou parcours TOFU/MOFU/BOFU n'est obligatoire. Choisir un sujet ne déclenche pas la rédaction. Demande ensuite « rédige le sujet choisi » : le writer reprend le brief sans recommencer les questions. Sans writer installé, l'assistant peut rédiger sur demande à partir du même brief.

## Trouver les angles de ta matière

Quand tu as déjà de la matière (une actu, des notes, une histoire, un brouillon, un sujet choisi), [linkedin-angle-finder](../skills/linkedin-angle-finder/README.fr.md) la tourne dans tous les sens et propose 5 à 6 angles vraiment différents : chacun ouvre sa propre discussion et finit sur sa propre chute. Raconter le même point en blague ou en dialogue n'est pas un autre angle, c'est la forme et la voix du rédacteur. Chaque angle vient avec l'émotion visée (tirée d'un fait de ta matière), la question ouverte qui fait lire jusqu'au bout, l'action qu'il appelle (partager, commenter, contredire) et son risque ou le fait qui manque. Dessous, au plus 3 angles à débloquer : forts mais il manque un fait précis, posé comme une question exacte ; ils ne sont jamais écrits tant que tu n'as pas donné ce fait. Une prise de position que tu n'as pas confirmée est marquée « à valider ». Il en recommande un, tu choisis puis il passe une fiche d'angle à Post Writer. Post Writer l'appelle de lui-même pour un nouveau post sans angle choisi.

```text
Utilise linkedin-angle-finder. Voici une actu : [article ou résumé avec sa source].
Trouve les différents angles avant que j'écrive quoi que ce soit.
```

## Rédiger un post complet

Télécharge le [ZIP linkedin-post-writer preview.39](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.39/linkedin-post-writer.zip) pour l'essayer.

```text
Utilise linkedin-post-writer. Rédige un seul post pour les designers freelances.
Un client valide ma maquette puis demande 2 écrans supplémentaires.
Je propose un devis séparé avant de commencer. Garde un ton direct.
N'invente ni sa réponse ni le résultat.
```

Il demande si tu veux 1 post ou plusieurs variantes uniquement quand ce choix manque. Il conserve une accroche déjà choisie. Sinon, il utilise `linkedin-hook-generator` lorsqu'il est disponible, choisit une ouverture puis poursuit la rédaction. Il signale cet usage réel hors du post. Sans ce skill, il travaille l'accroche directement.

Post Writer garde ta voix et te propose une structure à partir des faits que tu donnes. Il peut te proposer deux dialogues de suite si l'échange fait passer l'idée, sans inventer de répliques.

Si la matière conduit à un texte générique, il explique ce qui manque et propose des options adaptées : ajouter des détails réels, choisir une forme courte ou mettre le sujet de côté. L'auteur choisit le ton. Une version encore limitée reste un brouillon à enrichir. Il ne sauvegarde rien, ne déclenche pas d'analyse payante et ne programme ni ne publie rien.

### Rédiger un post de vente

Post Writer détermine d'abord le type de post. Un post de vente ou d'opportunité (objectif opportunités, offre dans le brief ou demande explicite) est confié à [linkedin-post-writer-sales](../skills/linkedin-post-writer-sales/README.fr.md) avec la matière et tous les choix déjà faits. Ce skill construit le post en 5 temps : une histoire humaine vraie en tension dans laquelle le lecteur se reconnaît (l'auteur ou un client ou un pair réel qui a donné son accord, jamais une personne inventée), le pourquoi et ce que ça coûtait, le déclic montré en avant / après, des preuves vraies puis l'offre avec son prix et son lien. Il propose 2 ou 3 histoires, puis 2 ou 3 formes, puis 3 versions dans des voix différentes et liste les faits à confirmer. Il n'invente jamais de résultat, de prix ni de lien.

Avant l'histoire, il part d'une fiche de l'offre remplie une fois (promesse, transformation, pour qui, mécanisme, prix et lien, problèmes, objections, déclencheurs, désirs, preuves sociales, chiffres d'usage, mots des clients, alternatives, réduction du risque, coulisses, nouveautés), préremplie avec ce que ton site ou tes posts disent déjà et vérifiée pour les contradictions. Chaque post choisit un angle dans cette fiche (jamais repris dans une série) et un des 9 types de post de vente (histoire humaine, problème-agitation-solution, calcul, cas client, coulisses, démonstration, objection, à contre-courant, annonce). Une fois l'histoire choisie, il collecte ce qui manque temps par temps en une question à choix multiple préremplie. À la fin, il propose d'enregistrer les versions en brouillons BarakaSocial puis de chercher une image avec Image Finder.

```text
Utilise linkedin-post-writer. Rédige un post de vente pour mon offre [nom, prix, lien].
Mon histoire : [le moment difficile, ce qu'il coûtait, ce qui a changé, les résultats avec leur source].
```

### Partir d'une image

Quand tu as déjà l'image (mème, capture, photo), Post Writer confie la demande à [linkedin-post-writer-from-image](../skills/linkedin-post-writer-from-image/README.fr.md). Il lit l'image et son mécanisme, vérifie d'où elle vient (et cherche le post d'origine pour créditer son auteur), écrit dans la fiche pourquoi c'est toi qui la publies, propose 3 angles (dont un hommage aux personnes représentées) avec une question facultative sur ce que tu as vraiment vécu puis écrit 3 versions où le texte raconte ce que l'image ne montre pas. Il n'invente jamais de souvenir et ne décrit jamais l'image dans le post. À la fin, il demande s'il faut garder l'image telle quelle ou l'adapter.

```text
Utilise linkedin-post-writer. Fais un post à partir de cette image : [image].
```

### Écrire le premier commentaire

« Mon post d'aujourd'hui » désigne une publication du profil LinkedIn personnel dans le fuseau du compte. Le skill vérifie la date de publication sur toutes les pages. S'il y a plusieurs résultats, il te demande lequel. Le numéro personnel `postNumber` est distinct du lien public, de l'UUID et de la destination.

Ton post : texte, référence claire à un échange accessible ou identifiant BarakaSocial avec connexion. Toute écriture exige une vérification de l'identifiant. Post tiers : texte fourni obligatoire, y compris dans un échange déjà accessible. Un lien ne suffit pas. Aucune recherche sur LinkedIn ou dans BarakaSocial.

[Côme · Commentaires](../skills/linkedin-comment-writer/README.fr.md) : Côme garde le contexte et passe la main. Un identifiant seul désigne le post sans dire si tu veux ajouter un commentaire ou répondre. Il ne te demande que l'intention. Si tu fournis aussi un commentaire reçu, il passe à Rita. Après une demande de premier commentaire depuis la rédaction ou le choix d'image, le résultat revient au skill de départ.

[Mona · Commentaires - Mes publications](../skills/linkedin-comment-writer-own/README.fr.md) : Mona complète ton post sans le répéter. Elle demande le lien annoncé s'il manque. Une histoire reste vraie ou devient une observation. Avant publication, elle peut enregistrer le premier commentaire après un accord distinct. Pour un ajout ou une entrée en attente, elle lit d'abord la liste. Sur ton profil personnel, elle peut programmer, publier sur un post publié, modifier ou annuler un envoi en attente. Un aperçu exact et un nouvel accord par action sont obligatoires. Elle relit le résultat. Sans connexion, copie seule et aucune gestion.

[Rita · Commentaires - Réponses](../skills/linkedin-comment-writer-reply/README.fr.md) : Rita répond à une personne en 1 à 4 lignes. Donne le texte exact du commentaire reçu en plus du post. Le premier commentaire de l'auteur ne le remplace pas. Question, témoignage, objection ou plaisanterie : elle adapte le ton à l'échange. Copie seule.

[Oscar · Commentaires - Autres publications](../skills/linkedin-comment-writer-external/README.fr.md) : Oscar part d'un passage précis et ajoute en 1 à 8 lignes une nuance, un vécu réel, un désaccord motivé, un prolongement, une question, de l'humour, une ironie sérieuse ou un soutien précis. Ni flatterie générique ni promotion. Copie seule.

Installe aussi le spécialiste voulu : [Mona](../skills/linkedin-comment-writer-own/README.fr.md#install), [Rita](../skills/linkedin-comment-writer-reply/README.fr.md#install), [Oscar](../skills/linkedin-comment-writer-external/README.fr.md#install). La mise à jour de Côme ne les installe pas.

```text
linkedin-comment-writer : Post #42, Léa écrit : « Et les 30 jours ? »
```

## Trouver une image

Image fournie ou licence compatible : aucun justificatif demandé. Les crédits et filigranes restent en place. Même si les droits sont inconnus, tu peux chercher, préparer, afficher et choisir un rendu normal sans justificatif. Avant le transfert, un avertissement en gras accompagne le visuel exact. Dans la même question, choisis de continuer malgré l'incertitude, de changer d'image ou d'annuler. L'association au brouillon BarakaSocial exige un accord distinct après l'aperçu reçu. Aucun envoi à LinkedIn. Un aperçu privé reste local. Si l'usage est interdit ou incompatible, le skill propose une alternative.

**Les droits de réutilisation de cette image n'ont pas pu être vérifiés. Il vous appartient de vérifier que vous pouvez l'utiliser.**

[linkedin-image-finder](../skills/linkedin-image-finder/README.fr.md) vérifie que le post est prêt, conseille un type d'image puis confie les photos réelles à [Photo contextuelle](../skills/linkedin-image-photo/README.fr.md), les mèmes à [linkedin-image-meme](../skills/linkedin-image-meme/README.fr.md) et les infographies à [linkedin-image-infographic](../skills/linkedin-image-infographic/README.fr.md). Pour un mème, tu coches les sources dans une question à choix multiple : ProgrammerHumor (mèmes déjà montés pour les développeurs, en premier), Imgflip (modèles vides), Visages humains et Montage légendé. Le nombre de propositions vaut pour chaque source. Image Meme lance les spécialistes choisis : [linkedin-image-meme-programmerhumor](../skills/linkedin-image-meme-programmerhumor/README.fr.md), [linkedin-image-meme-human](../skills/linkedin-image-meme-human/README.fr.md), [linkedin-image-meme-caption](../skills/linkedin-image-meme-caption/README.fr.md) et [linkedin-image-meme-imgflip](../skills/linkedin-image-meme-imgflip/README.fr.md) puis affiche un tableau par source dans la conversation. Quand l'agent n'affiche le tableau qu'à la fin de sa réponse, il te laisse regarder puis attend ton go ou ton numéro.

[Photo contextuelle](../skills/linkedin-image-photo/README.fr.md) est un type dans Image Finder : une vraie photo sans texte ajouté, pas une scène générée. Pour un mème, choisis [Montage légendé](../skills/linkedin-image-meme-caption/README.fr.md) : une photo au-dessus d'une légende sur fond blanc ou un titre puis deux lignes avec photos contrastées à gauche et texte à droite. Les sujets peuvent être différents. Installe le spécialiste de chaque parcours ou utilise-le directement. Si tu nommes le format, la question n'est pas reposée.

[Visages humains](../skills/linkedin-image-meme-human/README.fr.md) compare deux réactions de la même personne. Nomme cette source pour la choisir directement. La galerie précède les boutons. Historique local seulement après association vérifiée.

```text
Utilise linkedin-image-finder pour ce post. Je veux un mème, ProgrammerHumor et Imgflip, 3 chacune :
[post]
```

## Analyser un post

`linkedin-post-analyzer` nécessite le MCP BarakaSocial. Sans les outils ou les accès requis, il explique ce qui manque puis s'arrête au lieu d'inventer un score officiel. Télécharge le [ZIP linkedin-post-analyzer preview.39](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.39/linkedin-post-analyzer.zip) pour l'essayer.

```text
Utilise linkedin-post-analyzer. Analyse ce brouillon sans rien enregistrer.
Garde le texte inchangé et identifie l'amélioration la plus utile :
[colle le post]
```

Par défaut, il lit `get_analysis_criteria`, évalue le texte choisi puis appelle `preview_post_analysis` sans conserver de diagnostic. Si l'utilisateur demande explicitement d'enregistrer le diagnostic, il utilise `submit_post_analysis`. Pour un post identifié dans BarakaSocial, il lit le texte actuel avec `get_post`. Une version retouchée dans le chat ne remplace pas silencieusement la version enregistrée.

Le modèle du client produit l'évaluation éditoriale. BarakaSocial calcule le score officiel à partir de cette évaluation. Ce n'est pas une seconde analyse IA indépendante ni une prédiction de portée. Une demande d'analyse ne réécrit pas le texte. La correction exige une demande correspondante. Le skill distingue la version notée d'une version corrigée ensuite.

Plusieurs relecteurs peuvent contribuer uniquement sur demande explicite et si le client le permet. Ils examinent le même texte avec des périmètres complémentaires puis l'agent principal rassemble leurs observations réelles en une évaluation. Il n'invente pas de relecteurs, ne moyenne pas des scores imaginaires et ne relance pas des boucles de notation. Le skill ne crée, ne modifie, ne programme et ne publie aucun post. Enregistrer un diagnostic n'enregistre pas un post.

## Comparer un brouillon à tes meilleurs posts

[linkedin-post-compare-top](../skills/linkedin-post-compare-top/README.fr.md) répond à une question : ce brouillon, comparé à mes meilleurs posts du même type, il en est où ? Donne un postId BarakaSocial ou colle le texte. Il nomme la famille du brouillon (sujet, forme, ouverture, qui parle), le pose à côté de 3 à 5 de tes posts publiés de la même famille avec leurs impressions réelles et leur date, puis vérifie les ingrédients confirmés par ton playbook d'écriture (✅ présent, ❌ absent, ⚠️ partiel, avec la ligne citée). Il finit sur un verdict en une phrase et une seule correction prioritaire : d'abord la plus petite sans nouveau fait. Si la correction demande un fait que tu n'as pas écrit, il te pose la question au lieu d'inventer. Une statistique reste une observation, jamais une cause. Rien n'est prédit. Il n'écrit rien dans ton compte : Post Writer applique la correction et met à jour le post seulement après ton oui.

```text
Utilise linkedin-post-compare-top sur le post [postId].
Comparé à mes meilleurs posts du même type, il en est où ?
```

## Trouver la phrase à emporter

[linkedin-takeaway-line](../skills/linkedin-takeaway-line/README.fr.md) vérifie si ton post fini contient une phrase que le lecteur peut retenir et citer hors contexte. Il donne un verdict honnête. Si c'est utile, il propose quelques phrases construites seulement avec la matière du post, avec l'endroit où les insérer. Il peut conclure que ton post en a déjà une. Rien n'est enregistré sans ton accord.

```text
Utilise linkedin-takeaway-line sur ce post. Est-ce qu'il a une phrase à emporter ?
[colle le post]
```

## Comprendre ce qui marche dans tes posts

[linkedin-performance-review](../skills/linkedin-performance-review/README.fr.md) nécessite le MCP BarakaSocial. Il compare tes meilleurs posts et tes posts les plus faibles (sujets, formes, ouvertures, habitudes, images) pour trouver ce qui fait vraiment la différence. Une statistique reste une observation, jamais une cause. Il propose ensuite des mises à jour de ton playbook privé d'écriture et de visuels, appliquées seulement après ton accord.

```text
Utilise linkedin-performance-review. Compare mes meilleurs et mes plus faibles posts, puis dis-moi ce qui fait la différence.
```

## Améliorer un profil LinkedIn

[LinkedIn Profile Optimizer](../skills/linkedin-profile-optimizer/README.fr.md) travaille avec du texte ou des captures fournis sans compte obligatoire. Si tu demandes le profil enregistré dans BarakaSocial, il peut utiliser `get_linkedin_profile` et indique la date de récupération lorsqu'elle est disponible. Cette copie peut contenir des changements locaux. Ce n'est pas une lecture en direct de LinkedIn.

```text
Utilise linkedin-profile-optimizer. Relis mon titre et ma section Infos pour des fondateurs de startup qui cherchent un développeur freelance. Propose des changements sans inventer de résultats :
[colle les sections actuelles]
```

Tu choisis le titre, la description, la bannière ou plusieurs éléments. Les expériences servent de preuves sans être réécrites. Tu valides les éléments proposés puis reçois un tableau récapitulatif et des textes à copier. Un outil d'image disponible peut générer ou retoucher la bannière demandée ; sinon, le résultat est un brief clairement identifié. Les éléments non consultés ne sont pas évalués. Tu appliques toi-même les changements sur LinkedIn. Aucun score officiel ni enregistrement dans le compte.

<a id="personnaliser-les-3-skills"></a>
## Retenir tes préférences d'écriture

[linkedin-preferences](../skills/linkedin-preferences/README.fr.md) garde dans ton profil les règles de forme que tu choisis : des guillemets droits plutôt que « », pas d'emoji dans les listes, ne jamais signer avec un lien. Quand tu dis « je préfère », « toujours » ou « jamais » ou quand tu corriges la forme d'un texte écrit par un skill, les skills d'écriture te proposent « Retenir une préférence » dans leurs suites. Précilia te montre la règle exacte, sa portée et un exemple avant → après. Elle signale un doublon ou une ligne de ton playbook qu'elle contredit. Tu valides, refuses ou précises chaque règle. Rien n'est écrit sans ton oui, une règle refusée n'est plus proposée. Tous les skills d'écriture appliquent ensuite tes règles d'office. Une préférence est ton choix, pas un résultat mesuré : elle ne va jamais dans ton playbook.

```text
Utilise linkedin-preferences.
Retiens que je préfère les guillemets droits "" aux « » dans mes posts.
```

## Personnaliser les skills

La personnalisation est commune aux skills. Ce n'est pas un skill supplémentaire à installer. Chaque ZIP candidat contient `references/personalization.md` et `references/profile-schema.md` pour rester utilisable seul.

Tu peux demander :

```text
Personnalise ces skills LinkedIn pour moi. Réutilise ce que tu sais déjà.
Demande uniquement les préférences manquantes sur mon public, mon ton
et ce que je veux éviter. Garde ces choix dans cette conversation pour l'instant.
```

Le skill peut proposer une configuration facultative au premier usage ou répondre à une demande explicite de personnalisation. Aucun questionnaire n'est obligatoire pour traiter une demande déjà assez précise. Il utilise `AskUserQuestion` dans Claude Code ou `request_user_input` / `request_user_input_async` lorsque l'outil est disponible et autorisé dans le client actuel. Sinon, il pose les questions dans le chat. Il ne prend pas le silence pour une réponse et ne redemande pas les informations déjà fournies.

Tes instructions actuelles priment sur un profil enregistré. Une préférence pour un seul post ne devient pas automatiquement un réglage permanent. Les préférences communes orientent le ton, le public et la présentation. Elles ne remplacent pas les critères d'analyse de BarakaSocial et n'autorisent pas l'accès à un compte.

Pour conserver les préférences entre les sessions, demande leur enregistrement dans un emplacement privé de ton choix. Avec un accès aux fichiers, l'emplacement proposé est `~/.config/barakasocial/editorial-profile.json`, hors du dépôt et des dossiers des skills installés. Tous les skills d'écriture partagent ce fichier : linkedin-onboarding le remplit section par section et un skill qui a besoin d'une section manquante propose de la remplir dans la conversation puis reprend sa tâche. Ils n'écrivent pas de profil sans demande. Une mise à jour des instructions doit laisser ce fichier intact. Ne jamais committer de profil personnel ni l'inclure dans un ZIP distribué.

Sans accès à un stockage durable, les préférences restent dans la conversation. L'assistant peut fournir un profil à copier ou télécharger sans prétendre l'avoir enregistré ni promettre de le retrouver automatiquement. La configuration ne modifie pas le MCP et ne lit pas automatiquement les données personnelles du compte. Pour personnaliser après installation, demande explicitement d'installer **et de configurer** le skill ou configure-le au premier usage. Aucun questionnaire universel d'installation n'est supposé.

Le profil peut aussi conserver une direction éditoriale, des piliers, une expertise, des offres et des réactions souhaitées. Ces champs sont facultatifs. Les anciens profils restent utilisables sans migration. Une préférence de lien n'est pas une règle de portée LinkedIn. Les objectifs de campagne et les choix propres à un post restent temporaires sauf demande explicite. Les champs inconnus sont préservés lors des mises à jour. Plusieurs auteurs utilisent des profils distincts.

### Construire et conserver le contexte partagé

Le Topic Finder aide à définir le monde du lecteur : situations, aspirations, contraintes, questions, critères de décision et émotions rapportées ou supposées. Il réutilise le profil choisi et les souvenirs réellement accessibles dans le client. Il indique ce qu'il infère au lieu de présenter une interprétation comme ta conviction.

Après avoir établi de nouvelles informations utiles, il propose de les enregistrer en précisant lesquelles. Accepter cette proposition autorise la sauvegarde annoncée. Refuser ou ne pas répondre laisse les informations dans la conversation. Les autres skills peuvent ensuite relire le même fichier privé sans refaire l'entretien.

```text
Utilise linkedin-topic-finder. Reprends mon profil éditorial et le contexte disponible.
Aide-moi à préciser le monde de mes lecteurs puis propose 3 sujets.
Distingue les observations des hypothèses et propose-moi de conserver les éléments utiles.
Ne rédige pas encore.
```

Le [schéma partagé](../skills/linkedin-topic-finder/references/profile-schema.md) conserve la version 1. Il ajoute les champs facultatifs `editorial.reader_world` et `editorial.author_perspectives`. Chaque entrée garde un ID, son contenu, une origine et une distinction entre propos rapporté et inférence. Une date d'enregistrement est ajoutée quand elle est disponible. Répéter une sauvegarde identique ne crée pas de doublon.

Ce profil contient des résumés utiles, pas une copie complète de tes échanges clients. Les sujets proposés, les brouillons et les objectifs propres à un post restent dans la conversation. Sans accès aux fichiers, le skill peut fournir le JSON à conserver sans prétendre l'avoir enregistré.

## Mettre à jour

Les 25 skills vérifient eux-mêmes leurs mises à jour. Une fois toutes les 48 heures au plus, quand un skill est utilisé dans un client qui autorise Python, le réseau et les fichiers locaux, il lit le catalogue officiel et propose une nouvelle version une seule fois, après ta tâche (Mettre à jour ou Plus tard). Rien n'est remplacé sans ton accord : l'archive et chaque fichier sont vérifiés, l'ancienne version est sauvegardée et ton profil privé reste intact. Trois catalogues se partagent le travail, chacun avec son propre cache : `updates.json` (Topic Finder, Hook Generator, Post Writer, Post Analyzer, Profile Optimizer), `image-updates.json` (Image Finder) et `more-updates.json` (les 19 autres).

Les 19 autres (Angle Finder, Comment Writer, Comment Writer External, Comment Writer Own, Comment Writer Reply, Image Infographic, Image Meme, Image Meme Caption, Image Meme Human, Image Meme Imgflip, Image Meme ProgrammerHumor, Image Photo, Onboarding, Performance Review, Post Compare Top, Post Writer From Image, Post Writer Sales, Preferences et Takeaway Line) utilisent le contrôle de `more-updates.json`. Un skill ne peut pas l'acquérir tout seul : si tu as installé l'un d'eux en preview.33 ou avant, réinstalle-le une fois à la main depuis un ZIP qui le contient (ou avec la demande ci-dessous) puis il te proposera lui-même les suivantes.

Pour mettre à jour à la main ou dans un client sans ce contrôle, dans Claude Code :

```text
Compare mon skill linkedin-hook-generator avec la dernière version publiée sur
https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases
Indique les changements puis mets-le à jour en conservant mes adaptations locales.
Si mon skill vient d'un autre dépôt, signale-le avant de le remplacer.
Ne touche pas aux autres skills ni à la configuration MCP.
```

Dans Claude, télécharge le ZIP de la nouvelle version et remplace la version installée depuis l'interface de gestion des skills.


### Topic Finder : preview.12

La preview.12 ajoute le parcours thèmes et public → idée ou objectif du post → traitement → sujets. Les grandes idées restent facultatives. Utilise le ZIP versionné indiqué ci-dessus. La mise à jour est manuelle et conserve le profil privé séparé du skill.


## Contrôle partagé des mises à jour (preview.14)

La preview.14 ajoute un contrôle partagé toutes les 48 heures à l'utilisation si le client dispose de Python, du réseau et du stockage persistant autorisés. Le contrôle ne remplace rien. Une nouvelle version est proposée une fois ; son installation attend ton accord. Les préférences privées restent séparées.

Sans accès à l'installation, l'assistant propose le ZIP officiel à importer manuellement. Sans stockage persistant, il limite les contrôles à la conversation. Les plugins gérés utilisent leur propre gestionnaire. Les anciennes installations nécessitent une première mise à jour manuelle pour recevoir ce mécanisme. La preview.14 est publiée ; utilise les liens de téléchargement versionnés ci-dessus.

Voir [le fonctionnement et la procédure de publication](decisions/003-skill-updates.fr.md). Aucun processus planifié en arrière-plan.
