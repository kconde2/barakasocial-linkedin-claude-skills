# Le système

La vue d'ensemble. Cliquer sur une étape ouvre son processus.

Les données font foi : posts publiés, stats et images. Les skills portent la méthode, les playbooks privés portent les preuves de chaque auteur.

```mermaid
flowchart TD
    ONB["0. Onboarding<br/>profil par sections<br/>reprise possible"] -.-> SUJ
    SUJ["Sujet<br/>Topic Finder<br/>Comparer les situations pour ouvrir la discussion"] --> ANG["Angle<br/>Angle Finder<br/>5 à 6 angles vraiment différents"]
    MAT(["Matière déjà là<br/>actu, notes, histoire"]) --> ANG
    ANG --> ECR
    ECR -. "nouveau post sans angle choisi" .-> ANG
    SUJ -. "angle déjà choisi" .-> ECR["Écrire un post<br/>Post Writer (aiguilleur) + Hook Generator<br/>+ Takeaway Line (facultatif)"]
    SUJ -- "sujet opportunités" --> VEN
    ECR -- "post de vente" --> VEN["Post de vente<br/>Post Writer Sales<br/>5 temps"]
    VEN --> VER
    ECR -- "post depuis une image" --> PIM["Post depuis une image<br/>Post Writer From Image<br/>le texte raconte ce que l'image ne montre pas"]
    PIM --> VER
    FINI(["Post déjà écrit"]) --> VER
    ECR --> VER{"Verdict<br/>Post Analyzer<br/>ou verdict rapide de Post Writer"}
    VER -- faible --> ECR
    VER -. "face à mes meilleurs posts" .-> BEN["Comparer un brouillon<br/>Post Compare Top<br/>famille de référence + ingrédients du playbook"]
    BEN -. "correction prioritaire" .-> ECR
    BIL -.->|"lignes confirmées"| BEN
    VER -- prêt --> IMG["Trouver une image<br/>Image Finder"]
    IMG --> MEM["Mème<br/>Image Meme<br/>ProgrammerHumor · Imgflip · Visages humains · Montage légendé"]
    IMG --> PHOTO["Photo contextuelle<br/>Image Photo"]
    PHOTO --> ENR
    IMG --> INF["Infographie<br/>Image Infographic"]
    IMG --> ENR["Enregistrer dans BarakaSocial<br/>brouillon sans date + image<br/>accord d'envoi puis accord sur aperçu"]
    MEM --> ENR
    INF --> ENR
    ECR -.->|"facultatif"| COM["Premier commentaire<br/>Comment Writer<br/>une seule question, boucle jusqu'à plaire"]
    ENR -.->|"facultatif"| COM
    ENR --> PUB(["Publication<br/>par l'auteur"])
    PUB --> BIL["Bilan<br/>Performance Review"]
    BIL -.->|"playbook d'écriture"| ECR
    BIL -.->|"playbook visuel"| IMG
    ECR -.->|"préférence dite ou corrigée"| PRF["Retenir une préférence<br/>Preferences<br/>validée règle par règle"]
    VER -.-> PRF
    PRF -.->|"règles du profil"| ECR
    click ONB href "#07-onboarding" "Ouvrir le processus"
    click ECR href "#02-ecrire-un-post" "Ouvrir le processus"
    click ANG href "#11-trouver-un-angle" "Ouvrir le processus"
    click BEN href "#12-comparer-un-brouillon" "Ouvrir le processus"
    click VEN href "#08-post-de-vente" "Ouvrir le processus"
    click PIM href "#09-post-depuis-une-image" "Ouvrir le processus"
    click VER href "#02-ecrire-un-post"
    click FINI href "#02-ecrire-un-post"
    click IMG href "#03-trouver-une-image"
    click MEM href "#04-meme"
    click INF href "#06-infographie"
    click BIL href "#05-bilan"
    click COM href "#10-premier-commentaire"
    click PRF href "#13-retenir-une-preference" "Ouvrir le processus"
```

- Fin de chaque skill : une seule question avec les 2 à 4 étapes suivantes possibles, la recommandée en premier, plus « arrêter ici ». Rien ne s'enchaîne sans le choix de l'utilisateur. Carte partagée : `references/process.md`, identique dans les 22 skills.
- Enregistrer : seulement avec un connecteur BarakaSocial et l'accord explicite de l'auteur. Brouillon sans date, image associée après confirmation de l'aperçu. Jamais de programmation ni de publication par les skills. Sans connecteur : le texte et le fichier.
- Onboarding (étape 0) : jamais un préalable. Un skill qui a besoin d'une section manquante la fait remplir sur place puis reprend sa tâche (voir l'onboarding).
- Profile Optimizer vit à côté du flux : profil (titre, à propos, bannière) appliqué à la main.
- Skills : `skills/` du dépôt. Playbooks et journal : `~/.config/barakasocial/` (privés).
- Règle : un skill par étape, un fichier par variante (formes, styles, variantes d'infographie).
- Skills d'image : préfixe `linkedin-image-*`. Image Finder aiguille, Image Photo, Image Meme et Image Infographic sont les spécialistes. Image Meme aiguille à son tour vers ses spécialistes de source : Image Meme ProgrammerHumor, Image Meme Imgflip, Image Meme Human et Image Meme Caption.
- Écriture : Post Writer aiguille selon le type de post. Les posts de vente et d'opportunité vont à Post Writer Sales (5 temps), les posts construits sur une image que l'auteur a déjà vont à Post Writer From Image, les autres restent dans Post Writer. D'autres spécialistes (histoire, opinion, calcul) pourront s'ajouter à la table de routage.
- Sujet : pour ouvrir la discussion, Topic Finder compare les enjeux et les désaccords réels à partir des sources autorisées. Pour reprendre une conviction confirmée, il cherche une situation, une décision ou une preuve nouvelle et signale les doublons et les éléments manquants.
- Angle : Angle Finder part d'une matière déjà là et propose 5 à 6 angles vraiment différents (chacun ouvre sa propre discussion), avec l'émotion visée, la question ouverte et l'action du lecteur. Post Writer l'appelle pour un nouveau post sans angle choisi puis écrit l'histoire et la forme de l'angle choisi. Topic Finder trouve de quoi parler, Angle Finder tourne une matière donnée dans tous les sens.
- Premier commentaire : Comment Writer, facultatif après l'écriture ou l'enregistrement d'un post. Seul le premier commentaire sous son propre post est disponible ; le deuxième commentaire et la réponse à un commentaire viendront plus tard.
- Comparer un brouillon : Post Compare Top, facultatif au verdict. Il pose le brouillon à côté de 3 à 5 posts publiés de l'auteur de la même famille (sujet, forme, ouverture, posture) avec leurs impressions réelles, vérifie les ingrédients confirmés du playbook d'écriture puis donne une seule correction prioritaire. Aucune prédiction, aucune écriture dans le compte.
- Préférences : Preferences (Précilia) garde dans le profil les règles de forme que l'auteur choisit (guillemets, tournures, mise en forme), seulement après sa validation, règle par règle. Les skills d'écriture la proposent en suite quand l'auteur dit une préférence ou corrige la forme de leur texte puis appliquent ensuite les règles d'office. Une préférence n'est pas un résultat mesuré : elle ne va jamais dans le playbook.
- En direct, en relais ou après retouche : conserver les crédits et le statut des droits. Droits inconnus : avertissement en gras sur le visuel exact et choix dans la demande de transfert. Association au brouillon seulement après accord distinct sur l'aperçu reçu.
