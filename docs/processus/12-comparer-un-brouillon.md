# Comparer un brouillon

Skill : Post Compare Top. Répond à une question : ce brouillon, comparé à mes meilleurs posts du même type, il en est où ? Part d'un postId BarakaSocial ou d'un texte collé. Directement ou appelé par un autre skill (mode routé). Lit le post nommé, les posts publiés de l'auteur avec leurs statistiques et le playbook d'écriture en lecture seule. N'écrit rien dans le compte.

```mermaid
flowchart TD
    A(["Brouillon<br/>postId ou texte collé"]) --> R["1. Lire le post<br/>texte exact · statut · date de programmation<br/>part dans les 48 heures : le signaler"]
    CALL(["Post Writer ou Post Analyzer"]) -- "mode routé" --> R
    R --> FA["2. Famille<br/>sujet · forme · mécanisme d'ouverture · posture<br/>chacun avec la ligne citée"]
    FA --> RF["3. Références<br/>3 à 5 posts publiés de la même famille<br/>find_reference_posts, sinon list_posts trié par impressions<br/>proche par le sujet ou par la forme<br/>statistiques anciennes signalées"]
    RF --> PB["4. Playbook<br/>lignes Confirmed = ingrédients<br/>hypothèses = pistes"]
    PB --> RIEN{"Ni référence<br/>ni playbook ?"}
    RIEN -- oui --> STOP0(["Le dire<br/>Post Analyzer ou Performance Review"])
    RIEN -- non --> TB["5. Deux tableaux<br/>famille de référence : post · impressions · date · ouverture<br/>ingrédients : taux du playbook · ✅ ❌ ⚠️ · ligne citée"]
    TB --> VD["6. Verdict en une phrase<br/>une seule correction prioritaire<br/>d'abord la plus petite sans nouveau fait<br/>fait absent : la question exacte à l'auteur"]
    VD -- "mode routé" --> BACK(["Retour à l'appelant"])
    VD -- "mode direct" --> NX{"Suite ?<br/>suites écrites en fin de message<br/>go : carte de question native au tour suivant"}
    NX -- "appliquer la correction" --> W(["Post Writer<br/>correction ciblée ou affinage<br/>mise à jour après un oui"])
    NX -- "donner le fait manquant" --> VD
    NX -- "nouvelle version" --> R
    NX -- "analyse officielle" --> AN(["Post Analyzer<br/>mode routé"])
    NX -- "arrêter ici" --> STOP([Fin])
    click W href "#02-ecrire-un-post"
    click CALL href "#02-ecrire-un-post"
    click STOP0 href "#05-bilan"
```

- Famille : sujet, forme (calcul, scène, dialogue, caricature, actualité, liste…), mécanisme d'ouverture et posture (qui parle). Une famille lue dans le texte reste une inférence quand elle n'est pas évidente.
- Références : priorité aux meilleurs posts. Chaque référence est marquée proche par le sujet ou proche par la forme. Une statistique est une observation, jamais une cause. Les chiffres jamais lus ou vieux de plus de 7 jours sont signalés ; les posts avec moins de 3 jours de données sont exclus.
- Playbook : seules les lignes confirmées comptent comme ingrédients, avec leurs taux meilleurs et moins bons. Sans playbook, la comparaison se fait seulement avec les posts de référence et chaque ligne est marquée comme inférence.
- Correction : une seule, cherchée d'abord sans nouveau fait (remonter la meilleure phrase en ouverture, supprimer un passage qui répète). La version corrigée n'est montrée que si elle n'invente rien et respecte la voix du profil. Un fait absent (scène vécue, réplique réelle, chiffre) devient une question exacte à l'auteur.
- Aucune prédiction de portée ni de score. Une fourchette éventuelle est l'écart habituel de l'auteur, jamais une prévision.
- Rien n'est écrit dans le compte par ce skill. Post Writer applique la correction et met à jour le post seulement après un oui donné après sa question.
