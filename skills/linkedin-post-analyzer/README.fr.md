# LinkedIn Post Analyzer

Une histoire raconte directement ce qui se passe. Aucun dialogue, conflit ou retournement n'est obligatoire.

**Rachel · Relectrice**, la relectrice de ton [équipe éditoriale](../../README.fr.md#ton-équipe-éditoriale), qui dit si c'est prêt.

[← Tous les skills](../../README.fr.md) · [English](README.md)

Comprends ce qui fonctionne dans un brouillon et l'amélioration la plus utile avec l'analyse BarakaSocial.

**Prérequis :** un compte BarakaSocial et son connecteur MCP accessibles dans ton client. Installer le skill ne connecte pas le compte.

[Installer](#install) · [Utiliser](#use) · [Exemples à copier](#examples) · [Personnaliser](#personalize)

<a id="install"></a>
## Installer ce skill

**Dans Claude Code ou Codex**, copie cette demande dans une conversation :

```text
Installe linkedin-post-analyzer dans mes skills personnels pour ce client.
Dépôt : https://github.com/kconde2/barakasocial-linkedin-claude-skills
Dossier : skills/linkedin-post-analyzer
Utilise la version du dépôt et copie SKILL.md avec tout le dossier references/.
Lis les instructions avant l'installation. Si ce skill existe déjà,
compare son origine et son contenu avant de le remplacer.
Conserve mes préférences personnelles et ma configuration MCP.
```

**Dans Claude avec import ZIP :** télécharge le [ZIP preview.39](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.39/linkedin-post-analyzer.zip) puis importe l'archive complète dans la gestion des skills. Elle contient `SKILL.md` avec trois références communes et le script de mise à jour. [Options d'installation](../../docs/guide.fr.md).

[Voir les options d'installation et de mise à jour](../../docs/guide.fr.md)

<a id="use"></a>
## Utiliser le skill

Après installation, copie cet exemple en remplaçant la matière par la tienne :

```text
Utilise linkedin-post-analyzer.
Analyse ce brouillon sans rien enregistrer. Garde le texte inchangé et identifie l'amélioration la plus utile : [colle le post].
```

**Ce que tu obtiens :** Les points forts, le défaut principal, les retouches proposées et le score renvoyé par BarakaSocial. L'assistant évalue le texte puis BarakaSocial calcule le score. Cette note ne prédit pas la portée. À part, sans toucher au score, deux avertissements sur le pourquoi : aucun pourquoi (même à deviner) ou un pourquoi qui est ton produit ; et deux sur qui agit : propos abstrait où personne n'agit, conseil abstrait donné au lecteur. À côté du score, à part aussi, l'émotion : laquelle le lecteur ressent, avec quelle force et d'où elle vient (un passage ou l'image). Un post qui ne fait qu'expliquer, lister ou rassurer est signalé plat, avec une piste tirée de ta matière.

Par défaut, aucun diagnostic n'est enregistré et le texte reste inchangé. Demande explicitement une correction ou la sauvegarde du diagnostic si tu le souhaites. Sans MCP, le skill explique ce qui manque puis s'arrête. Il ne publie jamais de post.

**Étape suivante :** À la fin de chaque exécution, le skill propose en une question les étapes suivantes possibles du processus BarakaSocial (image, correction ciblée, enregistrement en brouillon), la recommandée en premier, puis attend ton choix. L'enregistrement d'un brouillon dans BarakaSocial se fait seulement avec ton accord explicite. Rien n'est jamais programmé ni publié.

<a id="examples"></a>
## Demandes prêtes à copier

Ces demandes sont à coller dans la conversation après installation. Remplace les éléments entre crochets par tes informations. Ce ne sont pas des commandes de terminal.

Tous ces exemples nécessitent le MCP BarakaSocial. Enregistrer un diagnostic ne crée ni ne modifie un post.

### Analyser un texte sans sauvegarde

```text
Utilise linkedin-post-analyzer.
Analyse ce texte sans rien enregistrer ni réécrire. Explique le principal point à améliorer :
[post]
```

### Analyser un post du compte

```text
Utilise linkedin-post-analyzer.
Lis mon post BarakaSocial [ID du post] et analyse sa version actuelle sans enregistrer le diagnostic ni modifier le post.
```

### Analyser puis corriger dans le chat

```text
Utilise linkedin-post-analyzer.
Analyse ce texte puis propose une version corrigée dans cette conversation. Ne modifie aucun post du compte et n'enregistre rien :
[post]
```

### Enregistrer uniquement le diagnostic

```text
Utilise linkedin-post-analyzer.
Analyse mon post BarakaSocial [ID du post] et enregistre son diagnostic dans BarakaSocial. Garde le texte du post inchangé.
```

<a id="personalize"></a>
## Personnaliser

Tu peux préciser ton public, ton ton et ce que tu veux éviter. Le skill demande uniquement ce qui manque. Cette étape est facultative.

> Personnalise ce skill pour les dirigeants de petites agences. Ton direct, humour léger et aucune question finale automatique. Garde ces choix dans cette conversation.

[Conserver des préférences partagées](../../docs/guide.fr.md#personnaliser-les-skills)

[Lire les instructions du skill](SKILL.md) · [Retour au catalogue](../../README.fr.md)
