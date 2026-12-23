# Post depuis une image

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

Skill : Post Writer From Image. Écrit un post à partir d'une image que l'auteur a déjà (mème, capture, photo, dessin). Ici l'image est fixe et le texte s'adapte, l'inverse du chemin habituel (post puis Image Finder). Arrive depuis Post Writer (aiguillage) ou sur demande directe. Lit le profil (qui je suis, cible, voix) et les playbooks.

```mermaid
flowchart TD
    A(["Post Writer : post à partir d'une image<br/>ou demande directe"]) --> L["1. Lire l'image<br/>personnages · textes · découpage<br/>mécanisme : situation + chute en une phrase"]
    L --> C["2. Vérifier l'image<br/>origine · crédits et filigranes gardés<br/>vrai visage, noms de tiers signalés"]
    C --> O{"Vient du post<br/>de quelqu'un d'autre ?"}
    O -- oui --> OR["Retrouver le post d'origine<br/>créditer son auteur, avec accord<br/>prendre un autre angle<br/>jamais recopier son texte"] --> W
    O -- non --> W["3. Relier à l'auteur<br/>le pourquoi dans la fiche, dit ou à deviner<br/>jamais le produit"]
    W --> AQ["4 + 5. Un seul appel<br/>3 angles dont l'hommage<br/>+ 1 question facultative de matière vraie<br/>« ça vous est arrivé ? »"]
    AQ --> CA{Choix}
    CA -- "d'autres / mon angle" --> AQ
    CA -- "angle + vécu" --> V
    CA -- "angle + non : observation" --> V["6. Fiche puis 3 versions · 3 voix<br/>le texte raconte ce que l'image ne montre pas<br/>jamais « sur cette image on voit »<br/>+ faits à confirmer"]
    V --> CV{Choix}
    CV -- "autres voix / modifier / combiner" --> V
    CV -- "une version" --> AD{"7. Adapter l'image ?"}
    AD -- "garder telle quelle" --> NEXT
    AD -- "traduire, chute en rouge, recadrer" --> ED["Retouche comme Image Meme<br/>crédits gardés, contrôle en taille réelle"] --> NEXT
    NEXT{"Étape suivante ?<br/>une question, la recommandée en premier"}
    NEXT -- "analyse officielle" --> AN([Post Analyzer])
    NEXT -- enregistrer --> SAVE(["Brouillon BarakaSocial + image<br/>sans date, accord d'envoi puis accord sur aperçu"])
    NEXT -- "phrase à emporter" --> TK([Takeaway Line])
    NEXT -- "arrêter ici" --> STOP([Fin])
    click A href "#02-ecrire-un-post"
    click ED href "#04-meme"
```

Les 7 étapes :

1. Lire l'image : la regarder vraiment, décrire personnages, textes, découpage et son mécanisme. Ne jamais décrire ce qu'on ne voit pas.
2. Vérifier l'image : d'où elle semble venir, crédits et filigranes gardés. Un vrai visage, des noms de tiers ou un texte blessant sont signalés en une ligne ; les droits inconnus seuls ne bloquent pas un mème courant. Si l'image vient du post de quelqu'un d'autre, le skill cherche ce post (recherche inversée, filigrane, pseudo ou question à l'auteur) pour créditer son auteur (en premier commentaire par défaut, avec l'accord de l'auteur) et voir l'angle déjà pris.
3. Relier à l'auteur : le pourquoi est écrit dans la fiche, sur sa ligne, marqué dit ou à deviner. Le produit ou l'offre n'est jamais le pourquoi.
4. Trois angles : trois lectures de la même image (ce qu'elle montre, ce que diraient les personnes représentées, un hommage à ces personnes, ce que l'auteur y répond), le conseillé en premier.
5. Une question de matière vraie : une seule, facultative, dans le même appel que les angles, avec l'option « non, écris-le en observation ». Un vécu devient un fait raconté au passé ; un « non » garde le post en observation. Jamais de scène, citation, chiffre ni date inventés.
6. Écrire : règles de Post Writer pour le pourquoi, le temps, qui agit, la forme et les voix. Le texte raconte ce que l'image ne montre pas (l'avant ou l'après, ce qui a changé, la réponse de l'auteur), peut y faire un clin d'œil et ne met pas la chute aux mêmes mots dans l'image et dans la dernière ligne.
7. Adapter l'image : la garder telle quelle (choix valable) ou traduire ses textes, mettre la chute en rouge, recadrer, selon la section de retouche d'Image Meme.

- Post de vente construit sur une image : Post Writer From Image l'écrit en gardant les 5 temps de Post Writer Sales en tête.
- Fin : analyse officielle, enregistrement en brouillon avec l'image (accord explicite, sans date) ou phrase à emporter, la recommandée en premier, plus « arrêter ici ».
- En direct, en relais ou après retouche : conserver les crédits et le statut des droits. Droits inconnus : avertissement en gras sur le visuel exact et choix dans la demande de transfert. Association au brouillon seulement après accord distinct sur l'aperçu reçu.
