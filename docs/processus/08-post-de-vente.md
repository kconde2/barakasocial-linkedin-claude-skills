# Post de vente

Skill : Post Writer Sales. Écrit un post de vente ou d'opportunité en 5 temps. Arrive depuis Post Writer (aiguillage), depuis un sujet « opportunités » de Topic Finder ou sur demande directe. Lit le profil (cible, preuves, offre) et le playbook d'écriture.

```mermaid
flowchart TD
    A(["Post Writer : post de vente<br/>ou sujet opportunités<br/>ou demande directe"]) --> P{"Profil : cible, preuves, offre ?"}
    P -- "section manquante" --> J["Onboarding au fil de l'eau<br/>cette section, 3 questions max"]
    J --> FO
    P -- "continuer sans" --> FO
    P -- complet --> FO["Fiche d'offre<br/>une fois par offre, réutilisée<br/>préremplie : site, posts, playbook<br/>marquée déduite, avec la source"]
    FO --> CT{"Contradictions ?<br/>deux prix, deux promesses"}
    CT -- oui --> RS["L'auteur tranche"] --> AT
    CT -- non --> AT["Angle + type<br/>un appel, un bloc chacun<br/>angle = un élément de la fiche<br/>type = un des 9"]
    AT --> HS["Histoires humaines<br/>2 ou 3 en tableau<br/>personne · tension · transformation<br/>preuve · à confirmer"]
    HS --> CH{Choix}
    CH -- "d'autres / mon histoire" --> HS
    CH -- "une histoire" --> COL["Collecte de la matière<br/>un bloc par temps manquant, 5 max<br/>préremplie, choix multiple + texte libre"]
    COL --> CC{"Réponses contradictoires ?"}
    CC -- oui --> FU["Une question de suivi<br/>qui nomme le conflit"] --> RC
    CC -- non --> RC["Récap : une ligne par temps"]
    RC --> F["Formes<br/>chronologie · avant / après en blocs<br/>chiffre qui tombe · dialogue"]
    F --> CF{Choix}
    CF -- "d'autres / retour" --> F
    CF -- "une forme" --> B["Brief<br/>qui parle · à qui · offre, prix, lien<br/>place du lien · pourquoi maintenant"]
    B --> V["3 versions · 3 voix<br/>les 5 temps dans l'ordre<br/>+ faits à confirmer"]
    V --> CV{Choix}
    CV -- "autres voix / modifier" --> V
    CV -- "retour" --> HS
    CV -- "versions prêtes" --> SV{"1. Enregistrer ?<br/>toutes · la choisie · aucune"}
    SV --> SAVE(["Brouillons BarakaSocial<br/>avec accord, sans date"])
    SV --> IM{"2. Image ?"}
    SAVE --> IM
    IM -- non --> STOP([Fin])
    IM -- oui --> IMG(["Trouver une image<br/>sur la version choisie<br/>puis image jointe au brouillon"])
    click A href "#02-ecrire-un-post"
    click J href "#07-onboarding"
    click IMG href "#03-trouver-une-image"
```


Avant d'écrire :

- Fiche d'offre : promesse, transformation (de → vers), pour qui et pour qui pas, mécanisme unique, prix et lien, problèmes, objections et croyances derrière, déclencheurs, désirs, preuves sociales avec leur source, chiffres d'usage (inscriptions, utilisateurs, notes), mots des clients, alternatives (ce que la cible fait aujourd'hui), réduction du risque (plan gratuit, essai), coulisses (vrais chiffres, décisions, erreurs) et nouveautés. Le skill dit quels types de posts un bloc manquant bloque. Lue dans le profil (`editorial.offers`) ou fournie par l'auteur. Une preuve sociale sans source vérifiable ni accord de la personne reste une piste, pas un fait.
- Angle : chaque post vend à partir d'UN élément de la fiche (problème, objection, déclencheur, désir, preuve). 3 angles proposés, le conseillé en premier. Dans une série, jamais deux fois le même angle.
- Type : un des 9 types de post de vente, demandé avec l'angle.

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

Chaque type garde les 5 temps comme noyau fixe et finit par l'offre, son prix et son lien.

Collecte de la matière (après le choix de l'histoire) : un bloc par temps que le profil, la conversation ou la matière ne couvrent pas encore, 5 questions au plus, préremplies avec ce qui est connu. Plusieurs réponses cochables plus du texte libre. Deux réponses contradictoires donnent une question de suivi qui nomme le conflit, jamais un choix silencieux. Les 5 temps sont le noyau fixe ; les formulations et les blocs sautés viennent de la matière.

Fin de l'écriture, dans cet ordre : enregistrer (toutes les versions, la choisie ou aucune, brouillons sans date) puis image (non : fin ; oui : Image Finder sur la version choisie, image jointe au brouillon après confirmation). Les campagnes et les dates restent à l'auteur.

Les 5 temps, dans l'ordre :

1. Histoire humaine en tension : une personne que le lecteur reconnaît, dans un moment négatif. L'auteur ou une personne réelle (client, pair) avec son accord, jamais une personne inventée présentée comme réelle. La situation est celle de la cible.
2. Le pourquoi : ce que ça coûtait vraiment (argent, temps, famille, risque) et le lien avec l'enjeu de la cible.
3. Le déclic et la transformation : un avant / après que le lecteur peut visualiser et dans lequel il se projette.
4. La preuve : des résultats vrais avec leur source. Un chiffre douteux est vérifié avec l'auteur.
5. L'offre : ce que l'auteur a construit pour ce problème, son prix et son lien, jamais inventés. Le lien va dans le post par défaut ou en premier commentaire. Le skill signale une fois qu'un lien externe peut réduire la portée et qu'un post de vente se juge en inscriptions plutôt qu'en impressions.

- Le post reste utile à un lecteur qui n'achète pas. Jamais d'ouverture sur le produit ou le prix.
- Série de posts de vente : un post à la fois, une histoire et une preuve différentes à chaque post.
- Post de vente déjà écrit : Post Writer garde le verdict et propose de le vérifier avec les 5 temps de Post Writer Sales.
