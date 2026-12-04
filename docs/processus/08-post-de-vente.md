# Post de vente

Skill : Post Writer Sales. Écrit un post de vente ou d'opportunité en 5 temps. Arrive depuis Post Writer (aiguillage), depuis un sujet « opportunités » de Topic Finder ou sur demande directe. Lit le profil (cible, preuves, offre) et le playbook d'écriture.

```mermaid
flowchart TD
    A(["Post Writer : post de vente<br/>ou sujet opportunités<br/>ou demande directe"]) --> P{"Profil : cible, preuves, offre ?"}
    P -- "section manquante" --> J["Onboarding au fil de l'eau<br/>cette section, 3 questions max"]
    J --> HS
    P -- "continuer sans" --> HS
    P -- complet --> HS["Histoires humaines<br/>2 ou 3 en tableau<br/>personne · tension · transformation<br/>preuve · à confirmer"]
    HS --> CH{Choix}
    CH -- "d'autres / mon histoire" --> HS
    CH -- "une histoire" --> F["Formes<br/>chronologie · avant / après en blocs<br/>chiffre qui tombe · dialogue"]
    F --> CF{Choix}
    CF -- "d'autres / retour" --> F
    CF -- "une forme" --> B["Brief<br/>qui parle · à qui · offre, prix, lien<br/>place du lien · pourquoi maintenant"]
    B --> V["3 versions · 3 voix<br/>les 5 temps dans l'ordre<br/>+ faits à confirmer"]
    V --> CV{Choix}
    CV -- "autres voix / modifier" --> V
    CV -- "retour" --> HS
    CV -- "une version" --> NEXT{"Étape suivante ?<br/>une question, la recommandée en premier"}
    NEXT -- image --> IMG(["Trouver une image"])
    NEXT -- "analyse" --> ANA(["Post Analyzer"])
    NEXT -- enregistrer --> SAVE(["Brouillon BarakaSocial<br/>avec accord, sans date"])
    NEXT -- "post de vente suivant" --> HS
    NEXT -- "arrêter ici" --> STOP([Fin])
    click A href "#02-ecrire-un-post"
    click J href "#07-onboarding"
    click IMG href "#03-trouver-une-image"
```

Les 5 temps, dans l'ordre :

1. Histoire humaine en tension : une personne que le lecteur reconnaît, dans un moment négatif. L'auteur ou une personne réelle (client, pair) avec son accord, jamais une personne inventée présentée comme réelle. La situation est celle de la cible.
2. Le pourquoi : ce que ça coûtait vraiment (argent, temps, famille, risque) et le lien avec l'enjeu de la cible.
3. Le déclic et la transformation : un avant / après que le lecteur peut visualiser et dans lequel il se projette.
4. La preuve : des résultats vrais avec leur source. Un chiffre douteux est vérifié avec l'auteur.
5. L'offre : ce que l'auteur a construit pour ce problème, son prix et son lien, jamais inventés. Le lien va dans le post par défaut ou en premier commentaire. Le skill signale une fois qu'un lien externe peut réduire la portée et qu'un post de vente se juge en inscriptions plutôt qu'en impressions.

- Le post reste utile à un lecteur qui n'achète pas. Jamais d'ouverture sur le produit ou le prix.
- Série de posts de vente : un post à la fois, une histoire et une preuve différentes à chaque post.
- Post de vente déjà écrit : Post Writer garde le verdict et propose de le vérifier avec les 5 temps de Post Writer Sales.
