# Retenir les préférences de l'auteur

Statut : **cadrage validé par Kaba le 9 décembre 2026**. Rien n'est codé.

## Besoin

Kaba corrige parfois un texte produit par un skill parce qu'il préfère une autre forme. Exemple du 9 décembre 2026, sur le post 3604 : « sur le post je préfère les "" au « » ». Aujourd'hui, la préférence est appliquée au post en cours, puis oubliée. Elle n'a été retenue que parce que Kaba a demandé où l'écrire.

Le but : chaque préférence durable est repérée au moment où elle apparaît, proposée à l'auteur, et écrite dans son profil seulement s'il la valide. Tous les skills l'appliquent ensuite d'office.

## Ce qu'est une préférence

Une règle de forme ou de manière que l'auteur choisit, sans preuve chiffrée. Elle vaut tout de suite. Exemples : guillemets droits, vouvoiement, pas d'emoji dans les listes, ne jamais signer avec le lien de la newsletter.

Deux choses voisines restent ailleurs :

| | Où | Qui l'écrit | Exemple |
| --- | --- | --- | --- |
| Préférence de l'auteur | profil, `preferences` | ce nouveau skill, après accord | « Guillemets droits "…" » |
| Ce que ses chiffres montrent | `writing-playbook.md`, `visual-playbook.md` | Performance Review, après accord | « Quelqu'un en face dès l'accroche : 45 % / 16 % » |
| Un fait sur l'auteur | profil, sections de l'onboarding | Onboarding | « Freelance depuis 2017 » |

Une préférence qui contredit le playbook est possible : l'auteur garde la main. Le skill montre la ligne du playbook concernée avant la validation.

## Quand une préférence est repérée

Un signal clair suffit. Rien n'est déduit en silence.

1. **L'auteur le dit** : « je préfère », « toujours », « jamais », « à chaque fois », « arrête de », « ne mets plus ».
2. **L'auteur corrige un texte produit par un skill**, sur un point de forme qui peut valoir pour d'autres posts (ponctuation, tournure, mise en forme, ton). Une correction de fait ou de contenu propre à ce post n'est pas une préférence.
3. **L'auteur lance le skill lui-même** : « retiens que… », ou sans phrase précise pour faire le tri des corrections de la conversation.

Pas de signal : rien n'est proposé. Une même préférence n'est proposée qu'une fois par conversation.

## Le skill

Nom technique : `linkedin-preferences`. Nom d'équipe : **Précilia · Préférences** (l'équipe passe à 10 femmes et 9 hommes).

### Modes

- `direct` : l'auteur lance le skill. Il dit sa préférence, ou demande de relever celles de la conversation, ou veut voir, corriger ou retirer ses préférences enregistrées.
- `routed` : un autre skill l'appelle avec la préférence repérée et l'exemple. Il rend la main à l'appelant, qui repose ses suites restantes.

### Étapes

| # | Étape | Qui | Ce qu'elle fait |
| --- | --- | --- | --- |
| 1 | lecture | agent | Lit le profil (`preferences`, `preferences_refused`, `voice`, `avoid`) et le playbook en lecture seule |
| 2 | relevé | agent | Formule chaque préférence candidate en une règle courte, avec son exemple tiré de la conversation (avant → après) et sa portée |
| 3 | contrôle | agent | Doublon d'une règle déjà là, conflit avec une autre préférence, avec `voice` ou `avoid`, ou avec une ligne Confirmed du playbook, déjà refusée : le signaler |
| 4 | proposition | agent | Tableau dans le message final : règle exacte telle qu'elle sera écrite, portée, exemple, conflit éventuel |
| 5 | décision | auteur | Pour chaque règle : **valider**, **refuser** ou **préciser**. Préciser revient à l'étape 2 avec ses mots |
| 6 | écriture | auteur (accord) | Écrit seulement les règles validées, après un oui donné après la question ; note les refus |
| 7 | suite / retour | auteur ou agent | Direct : suites déclarées. Routed : retour à l'appelant |

Plusieurs préférences relevées d'un coup : une question par règle dans la même carte, jamais un seul « tout valider ».

### Voir et gérer

En direct, l'auteur peut aussi demander la liste de ses préférences. Le skill la montre en tableau, puis propose : en corriger une, en retirer une, en ajouter une, ou arrêter. Retirer ou corriger demande le même accord que l'ajout.

## Où c'est écrit

Dans le profil partagé (`~/.config/barakasocial/editorial-profile.json`), deux nouveaux champs :

```json
"preferences": [
  {
    "rule": "Guillemets droits \"…\" pour les répliques et les citations, jamais « … ».",
    "scope": "posts",
    "example": "« Pourquoi ? » → \"Pourquoi ?\"",
    "source": "correction du post 3604",
    "since": "2026-12-09"
  }
],
"preferences_refused": [
  { "rule": "…", "since": "2026-12-09" }
]
```

- `scope` : `posts`, `comments`, `images`, `profile` ou `all`. Un skill n'applique que les règles de sa portée.
- `voice` et `avoid` ne changent pas de rôle : `voice` décrit la manière d'écrire, `avoid` ce que l'auteur refuse sur le fond. Les règles de forme ponctuelles vont dans `preferences`.
- Le schéma (`references/profile-schema.md`, copie partagée) décrit ces champs. Un profil sans ces champs reste valide.

## Ce qui change dans les autres skills

1. **Lecture.** Tous les skills qui écrivent ou corrigent un texte lisent `preferences` (dans leur portée) en plus de `voice` et `avoid`, et les appliquent d'office. `scripts/check_post.py` ne change pas : il reste générique.
2. **Une suite de plus.** Les skills qui produisent du texte déclarent dans `flow.json` une suite `remember` : « Retenir une préférence (Préférences) », vers `linkedin-preferences` en mode routed, qui rend la main. Elle n'est proposée que quand un signal est apparu pendant le parcours. Skills concernés : Post Writer, Post Writer Sales, Post Writer From Image, Hook Generator, Takeaway Line, Post Analyzer, Post Compare Top, Comment Writer, Profile Optimizer.
3. **Règle commune** dans `references/process.md` : repérer un signal, ne rien écrire soi-même, proposer la suite `remember` en fin de parcours.

## Règles

- Rien n'est écrit sans un oui donné après la question. Le script le vérifie, comme pour l'enregistrement d'un post.
- La règle écrite est exactement celle que l'auteur a vue.
- Une règle refusée n'est plus proposée, sauf si l'auteur la redemande.
- Le skill n'applique pas la préférence aux posts déjà enregistrés. Il peut le proposer comme suite : la correction passe alors par Post Writer.
- Jamais dans un ZIP ni dans le dépôt : le profil reste privé.

## Hors périmètre

- Déduire une préférence d'une seule modification sans que l'auteur l'ait relevée.
- Modifier le playbook : c'est le rôle de Performance Review.
- Une mémoire générale de la conversation.

## Reprise de l'existant

La règle des guillemets, ajoutée le 9 décembre dans `voice`, passe dans `preferences` avec son exemple (validé par Kaba). Le déplacement se fait avec le nouveau skill, une fois publié, en lui montrant la règle.

## Vérifications avant publication

- Tests : le moteur refuse l'écriture sans oui frais ; une règle refusée n'est plus proposée ; `remember` déclarée dans les skills listés ; schéma et copies partagées identiques.
- Évals réelles : une correction de guillemets dans Post Writer mène à la suite `remember`, puis à l'écriture après accord ; une correction de fait n'en propose pas.
- Recette par Kaba sur un vrai post.

## Distribution

Nouveau skill et 9 skills modifiés en preview.32. Le nouveau skill demande aussi une PR sur `barakasocial-v0` pour la page publique des skills (jamais poussée sur `main`).

## Décisions de Kaba (9 décembre 2026)

| Question | Choix |
| --- | --- |
| Nom d'équipe | Précilia · Préférences |
| Où écrire | Champ dédié `preferences` (règle, portée, exemple, source, date), plus `preferences_refused` |
| Signaux | Les deux : ce que l'auteur dit et ses corrections de forme |
| Règle des guillemets | Déplacée de `voice` vers `preferences` |
