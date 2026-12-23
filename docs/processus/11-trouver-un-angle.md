# Trouver un angle

Le skill part de ce que tu apportes, même sans idée. Si ton intention est claire, il la reprend. Si toi seul peux la préciser, il te pose une question liée à ta situation. Le brief interne contient le sujet et l'intention ainsi que les faits et ton point de vue quand ils sont connus. Si tu demandes un texte, tu obtiens un seul post par défaut. Les variantes et le parcours guidé restent disponibles sur demande. Aucun enregistrement ni transfert sans accord.

```mermaid
flowchart LR
  A[Entrée] --> B{Intention claire ?}
  B -->|Oui| C[Sujet et intention]
  B -->|Non| D[Question ou pistes]
  D --> B
  C -->|Rédaction demandée| E[Texte et contrôles]
  C -->|Sujet seul| F[Choix du sujet]
```

## Parcours détaillé sur demande

Skill : Angle Finder. Part d'une matière déjà là (actu, notes, histoire, brouillon, sujet choisi) et la tourne dans tous les sens pour trouver les angles vraiment différents qu'elle permet, avant toute écriture. Appelé par Post Writer pour un nouveau post sans angle choisi (mode routé) ou directement. Lit le profil (qui je suis, cible, positions de l'auteur) et le playbook d'écriture en lecture seule.

```mermaid
flowchart TD
    A(["Matière déjà là<br/>actu · notes · histoire · brouillon · sujet"]) --> R["1. Lire la matière<br/>faits avec leur provenance :<br/>fait sourcé · vécu de l'auteur · position de l'auteur · inférence<br/>fait central manquant"]
    PW(["Post Writer<br/>nouveau post sans angle choisi"]) -- "mode routé" --> R
    R --> TH{"Matière assez solide ?"}
    TH -- "non" --> STOP0(["Demander le fait manquant<br/>ou Topic Finder"])
    TH -- oui --> AN["2. Angles<br/>tourner la matière dans tous les sens<br/>puis dans chaque famille de leviers<br/>un angle = une autre discussion et une autre chute<br/>2 listes : angles possibles · angles à débloquer"]
    AN --> TR["3. Tri<br/>fusionner les angles qui ouvrent la même discussion<br/>émotion tirée d'un fait · provenance · compris en 1 seconde<br/>prise de position sans avis de l'auteur : « à valider »<br/>angle à débloquer en doublon : « plus fort avec » sur l'angle possible<br/>fait que personne ne peut donner : angle retiré"]
    TR --> TB["4. Deux tableaux<br/>5 à 6 angles possibles : de quoi parle vraiment le post · émotion visée<br/>question ouverte · action du lecteur · risque<br/>dessous, 3 angles à débloquer au maximum : fait manquant en question exacte · d'où il viendrait<br/>+ angle recommandé en une ligne"]
    TB --> CH{"Choix de l'auteur<br/>outil de question natif<br/>au tour suivant"}
    CH -- "d'autres angles / mon angle" --> AN
    CH -- "un angle à débloquer" --> UQ["5. Fait manquant<br/>la question exacte, attendre la réponse"]
    UQ -- "fait donné : l'angle devient possible" --> PO
    UQ -- "pas de fait" --> CH
    CH -- "un angle possible" --> PO{"Prise de position<br/>à valider ?"}
    PO -- "oui" --> PQ["6. Position de l'auteur<br/>une question, dans ses mots"] --> FI
    PO -- "non" --> FI["7. Fiche de l'angle<br/>matière · angle · émotion · question ouverte<br/>action du lecteur · position · faits manquants"]
    CH -- arrêter --> STOP([Fin])
    FI -- "mode routé" --> BACK(["Retour à Post Writer<br/>qui continue à l'histoire et à la forme"])
    FI -- "mode direct" --> NX{"Étape suivante ?"}
    NX -- "écrire cet angle" --> W(["Post Writer<br/>ou Post Writer Sales"])
    NX -- "un autre angle" --> CH
    NX -- "d'autres sujets" --> TF(["Topic Finder"])
    NX -- "arrêter ici" --> STOP
    click PW href "#02-ecrire-un-post"
    click BACK href "#02-ecrire-un-post"
    click W href "#02-ecrire-un-post"
```

- Un angle, c'est ce dont parle vraiment le post : la discussion qu'il ouvre et la chute sur laquelle il finit. Deux angles sont distincts seulement si le post ouvrirait une autre discussion et finirait sur une autre chute. Raconter le même point autrement (forme, voix, blague) n'est pas un angle : c'est le travail de la forme et de la voix chez Post Writer.
- Exemple (synthétique) : une actu où une comptable passe à 4 jours payés 5 parce que son patron veut rendre aux salariés une part des gains de l'IA. Angles distincts : ce que facture un freelance quand l'IA le fait livrer plus vite, pourquoi seuls 5 salariés sur 20 profitent du temps libéré, le salarié mieux loti que le freelance, le freelance qui n'attend personne (travailler moins de jours si chaque jour vaut plus), le temps gagné aussitôt rempli (tickets, réunions) ; à contre-courant et à valider : le gain appartient au client.
- Deux listes : les angles possibles (la matière les soutient, l'auteur peut les choisir et les faire écrire) et dessous au plus 3 angles à débloquer (forts mais il manque un fait précis, posé comme une question exacte à l'auteur, avec d'où viendrait le fait : l'auteur ou une source externe). Un angle à débloquer n'est jamais écrit tant que le fait manque ; choisi, il déclenche la question puis devient un angle possible avec la réponse. Un angle dont le fait ne peut venir de personne (ce qu'un tiers a ressenti ou pensé) n'est pas affiché. Un angle à débloquer qui ouvre la même discussion qu'un angle possible n'est pas ajouté : on note `plus fort avec : <fait>` sur la ligne de l'angle possible.
- Leviers : la matière passe dans chaque famille du catalogue `references/leviers.md` (émotion forte, curiosité, surprise, pertinence, valeur, preuve, identité, conflit ou opinion). Un levier qui raconte seulement le même point autrement n'est pas un angle. Les avertissements du playbook de l'auteur l'emportent sur ce catalogue.
- Critères de l'auteur : sur le fond une émotion forte (rire, reconnaissance, fierté, colère, compassion, curiosité, surprise ou une autre émotion forte du catalogue de leviers) tirée d'un fait de la matière, jamais inventée ; sur la forme compris en 1 seconde et une lecture qui dure ; côté lecteur l'envie de partager, de commenter ou de contredire.
- Compris tout de suite n'est pas résolu tout de suite : chaque bloc se comprend à la première lecture (sans formule ambiguë comme « au même prix », qui peut vouloir dire le prix par jour ou le total) et la question ouverte reste ouverte jusqu'à la chute. Ces deux critères ne se prouvent que sur le texte écrit : l'angle les rend seulement possibles. La relecture de Post Writer les vérifie.
- Prise de position : un angle « avis contraire » demande la vraie position de l'auteur. Sans elle, il est marqué « à valider » et n'est jamais écrit comme l'avis de l'auteur.
- Rien n'est écrit, enregistré ni publié par ce skill. Un choix d'angle n'est pas une permission d'écrire.
