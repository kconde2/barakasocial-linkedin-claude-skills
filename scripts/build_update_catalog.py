"""Prepare a catalog from packaged skills. Publish only after checking uploaded release assets."""
import argparse
import json
from pathlib import Path
import zipfile
import tempfile

from skill_updates import SKILLS, REPOSITORY, digest, read_identity, validate_catalog, fetch, unpack
from package_skill import ROOT


DEFAULT_NOTES = "Contrôle partagé des mises à jour toutes les 48 heures. Installation après accord avec vérification et sauvegarde."
# Notes for new releases only; existing release records are never rewritten.
RELEASE_NOTES = {
    **{(name, "0.1.0-preview.42"): "Choix conservés dans la conversation. Ajout direct sur demande explicite si compatible, sinon confirmation après dépôt."
       for name in (
           "linkedin-angle-finder",
           "linkedin-comment-writer-external",
           "linkedin-comment-writer-own",
           "linkedin-comment-writer-reply",
           "linkedin-comment-writer",
           "linkedin-hook-generator",
           "linkedin-image-finder",
           "linkedin-image-infographic",
           "linkedin-image-meme-caption",
           "linkedin-image-meme-human",
           "linkedin-image-meme-imgflip",
           "linkedin-image-meme-programmerhumor",
           "linkedin-image-meme",
           "linkedin-image-photo",
           "linkedin-onboarding",
           "linkedin-performance-review",
           "linkedin-post-analyzer",
           "linkedin-post-compare-top",
           "linkedin-post-writer-from-image",
           "linkedin-post-writer-sales",
           "linkedin-post-writer",
           "linkedin-preferences",
           "linkedin-profile-optimizer",
           "linkedin-takeaway-line",
           "linkedin-topic-finder",
       )},
    ("linkedin-comment-writer-external", "0.1.0-preview.41"): "Carte commune : sujet et intention avant la rédaction. Angle facultatif.",
    ("linkedin-comment-writer-own", "0.1.0-preview.41"): "Carte commune : sujet et intention avant la rédaction. Angle facultatif.",
    ("linkedin-comment-writer-reply", "0.1.0-preview.41"): "Carte commune : sujet et intention avant la rédaction. Angle facultatif.",
    ("linkedin-comment-writer", "0.1.0-preview.41"): "Carte commune : sujet et intention avant la rédaction. Angle facultatif.",
    ("linkedin-hook-generator", "0.1.0-preview.41"): "Carte commune : sujet et intention avant la rédaction. Angle facultatif.",
    ("linkedin-image-finder", "0.1.0-preview.41"): "Carte commune : sujet et intention avant la rédaction. Angle facultatif.",
    ("linkedin-image-infographic", "0.1.0-preview.41"): "Carte commune : sujet et intention avant la rédaction. Angle facultatif.",
    ("linkedin-image-meme-caption", "0.1.0-preview.41"): "Carte commune : sujet et intention avant la rédaction. Angle facultatif.",
    ("linkedin-image-meme-human", "0.1.0-preview.41"): "Carte commune : sujet et intention avant la rédaction. Angle facultatif.",
    ("linkedin-image-meme-imgflip", "0.1.0-preview.41"): "Carte commune : sujet et intention avant la rédaction. Angle facultatif.",
    ("linkedin-image-meme-programmerhumor", "0.1.0-preview.41"): "Carte commune : sujet et intention avant la rédaction. Angle facultatif.",
    ("linkedin-image-meme", "0.1.0-preview.41"): "Carte commune : sujet et intention avant la rédaction. Angle facultatif.",
    ("linkedin-image-photo", "0.1.0-preview.41"): "Carte commune : sujet et intention avant la rédaction. Angle facultatif.",
    ("linkedin-onboarding", "0.1.0-preview.41"): "Carte commune : sujet et intention avant la rédaction. Angle facultatif.",
    ("linkedin-performance-review", "0.1.0-preview.41"): "Carte commune : sujet et intention avant la rédaction. Angle facultatif.",
    ("linkedin-post-analyzer", "0.1.0-preview.41"): "Carte commune : sujet et intention avant la rédaction. Angle facultatif.",
    ("linkedin-post-compare-top", "0.1.0-preview.41"): "Carte commune : sujet et intention avant la rédaction. Angle facultatif.",
    ("linkedin-post-writer-sales", "0.1.0-preview.41"): "Carte commune : sujet et intention avant la rédaction. Angle facultatif.",
    ("linkedin-preferences", "0.1.0-preview.41"): "Carte commune : sujet et intention avant la rédaction. Angle facultatif.",
    ("linkedin-profile-optimizer", "0.1.0-preview.41"): "Carte commune : sujet et intention avant la rédaction. Angle facultatif.",
    ("linkedin-takeaway-line", "0.1.0-preview.41"): "Carte commune : sujet et intention avant la rédaction. Angle facultatif.",
    ("linkedin-post-writer", "0.1.0-preview.41"): "Un texte par défaut avec un brief commun. Parcours guidé sur demande.",
    ("linkedin-post-writer-from-image", "0.1.0-preview.41"): "Comprendre le but du partage sans imposer trois angles ou trois versions.",
    ("linkedin-topic-finder", "0.1.0-preview.41"): "Partir du contexte ou poser une question utile sans questionnaire préalable.",
    ("linkedin-angle-finder", "0.1.0-preview.41"): "Explorer sur demande et transmettre le sujet et l'intention sans rouvrir les choix.",
    ("linkedin-post-writer", "0.1.0-preview.40"): "Récit naturel sans imposer de chute. Relecture des dialogues et des enchaînements.",
    ("linkedin-angle-finder", "0.1.0-preview.40"): "Deux angles peuvent aboutir à la même fin.",
    ("linkedin-topic-finder", "0.1.0-preview.40"): "Partir des situations sans inventer de scénario.",
    ("linkedin-post-analyzer", "0.1.0-preview.40"): "Distinguer émotion et dramatisation sans changer le barème.",
    ("linkedin-angle-finder", "0.1.0-preview.39"): "Parcours partagé des commentaires : orientation vers Mona, Rita ou Oscar.",
    ("linkedin-comment-writer", "0.1.0-preview.39"): "Côme oriente les commentaires. Installer séparément Mona, Rita ou Oscar selon le besoin.",
    ("linkedin-comment-writer-external", "0.1.0-preview.39"): "Oscar rédige un commentaire à copier sur le texte fourni du post d'un tiers.",
    ("linkedin-comment-writer-own", "0.1.0-preview.39"): "Mona rédige et gère les commentaires personnels avec vérification et accords distincts.",
    ("linkedin-comment-writer-reply", "0.1.0-preview.39"): "Rita répond à une personne sous votre post ou celui d'un tiers. Copie seule.",
    ("linkedin-hook-generator", "0.1.0-preview.39"): "Parcours partagé des commentaires : orientation vers Mona, Rita ou Oscar.",
    ("linkedin-image-finder", "0.1.0-preview.39"): "Parcours partagé des commentaires : orientation vers Mona, Rita ou Oscar.",
    ("linkedin-image-infographic", "0.1.0-preview.39"): "Parcours partagé des commentaires : orientation vers Mona, Rita ou Oscar.",
    ("linkedin-image-meme", "0.1.0-preview.39"): "Parcours partagé des commentaires : orientation vers Mona, Rita ou Oscar.",
    ("linkedin-image-meme-caption", "0.1.0-preview.39"): "Parcours partagé des commentaires : orientation vers Mona, Rita ou Oscar.",
    ("linkedin-image-meme-human", "0.1.0-preview.39"): "Parcours partagé des commentaires : orientation vers Mona, Rita ou Oscar.",
    ("linkedin-image-meme-imgflip", "0.1.0-preview.39"): "Parcours partagé des commentaires : orientation vers Mona, Rita ou Oscar.",
    ("linkedin-image-meme-programmerhumor", "0.1.0-preview.39"): "Parcours partagé des commentaires : orientation vers Mona, Rita ou Oscar.",
    ("linkedin-image-photo", "0.1.0-preview.39"): "Parcours partagé des commentaires : orientation vers Mona, Rita ou Oscar.",
    ("linkedin-onboarding", "0.1.0-preview.39"): "Parcours partagé des commentaires : orientation vers Mona, Rita ou Oscar.",
    ("linkedin-performance-review", "0.1.0-preview.39"): "Parcours partagé des commentaires : orientation vers Mona, Rita ou Oscar.",
    ("linkedin-post-analyzer", "0.1.0-preview.39"): "Parcours partagé des commentaires : orientation vers Mona, Rita ou Oscar.",
    ("linkedin-post-compare-top", "0.1.0-preview.39"): "Parcours partagé des commentaires : orientation vers Mona, Rita ou Oscar.",
    ("linkedin-post-writer", "0.1.0-preview.39"): "Parcours partagé des commentaires : orientation vers Mona, Rita ou Oscar.",
    ("linkedin-post-writer-from-image", "0.1.0-preview.39"): "Parcours partagé des commentaires : orientation vers Mona, Rita ou Oscar.",
    ("linkedin-post-writer-sales", "0.1.0-preview.39"): "Parcours partagé des commentaires : orientation vers Mona, Rita ou Oscar.",
    ("linkedin-preferences", "0.1.0-preview.39"): "Parcours partagé des commentaires : orientation vers Mona, Rita ou Oscar.",
    ("linkedin-profile-optimizer", "0.1.0-preview.39"): "Parcours partagé des commentaires : orientation vers Mona, Rita ou Oscar.",
    ("linkedin-takeaway-line", "0.1.0-preview.39"): "Parcours partagé des commentaires : orientation vers Mona, Rita ou Oscar.",
    ("linkedin-topic-finder", "0.1.0-preview.39"): "Parcours partagé des commentaires : orientation vers Mona, Rita ou Oscar.",
    ("linkedin-angle-finder", "0.1.0-preview.38"): "Processus partagé : avertissement sur les droits inconnus avant le transfert du visuel.",
    ("linkedin-comment-writer", "0.1.0-preview.38"): "Processus partagé : avertissement sur les droits inconnus avant le transfert du visuel.",
    ("linkedin-hook-generator", "0.1.0-preview.38"): "Processus partagé : avertissement sur les droits inconnus avant le transfert du visuel.",
    ("linkedin-image-finder", "0.1.0-preview.38"): "Choix du visuel sans justificatif et avertissement avant transfert si les droits restent inconnus.",
    ("linkedin-image-infographic", "0.1.0-preview.38"): "Choix du visuel sans justificatif et avertissement avant transfert si les droits restent inconnus.",
    ("linkedin-image-meme-caption", "0.1.0-preview.38"): "Choix du visuel sans justificatif et avertissement avant transfert si les droits restent inconnus.",
    ("linkedin-image-meme-human", "0.1.0-preview.38"): "Choix du visuel sans justificatif et avertissement avant transfert si les droits restent inconnus.",
    ("linkedin-image-meme-imgflip", "0.1.0-preview.38"): "Choix du visuel sans justificatif et avertissement avant transfert si les droits restent inconnus.",
    ("linkedin-image-meme-programmerhumor", "0.1.0-preview.38"): "Choix du visuel sans justificatif et avertissement avant transfert si les droits restent inconnus.",
    ("linkedin-image-meme", "0.1.0-preview.38"): "Choix du visuel sans justificatif et avertissement avant transfert si les droits restent inconnus.",
    ("linkedin-image-photo", "0.1.0-preview.38"): "Choix du visuel sans justificatif et avertissement avant transfert si les droits restent inconnus.",
    ("linkedin-onboarding", "0.1.0-preview.38"): "Processus partagé : avertissement sur les droits inconnus avant le transfert du visuel.",
    ("linkedin-performance-review", "0.1.0-preview.38"): "Processus partagé : avertissement sur les droits inconnus avant le transfert du visuel.",
    ("linkedin-post-analyzer", "0.1.0-preview.38"): "Processus partagé : avertissement sur les droits inconnus avant le transfert du visuel.",
    ("linkedin-post-compare-top", "0.1.0-preview.38"): "Processus partagé : avertissement sur les droits inconnus avant le transfert du visuel.",
    ("linkedin-post-writer-from-image", "0.1.0-preview.38"): "Choix du visuel sans justificatif et avertissement avant transfert si les droits restent inconnus.",
    ("linkedin-post-writer-sales", "0.1.0-preview.38"): "Processus partagé : avertissement sur les droits inconnus avant le transfert du visuel.",
    ("linkedin-post-writer", "0.1.0-preview.38"): "Processus partagé : avertissement sur les droits inconnus avant le transfert du visuel.",
    ("linkedin-preferences", "0.1.0-preview.38"): "Processus partagé : avertissement sur les droits inconnus avant le transfert du visuel.",
    ("linkedin-profile-optimizer", "0.1.0-preview.38"): "Processus partagé : avertissement sur les droits inconnus avant le transfert du visuel.",
    ("linkedin-takeaway-line", "0.1.0-preview.38"): "Processus partagé : avertissement sur les droits inconnus avant le transfert du visuel.",
    ("linkedin-topic-finder", "0.1.0-preview.38"): "Processus partagé : avertissement sur les droits inconnus avant le transfert du visuel.",
    ("linkedin-angle-finder", "0.1.0-preview.37"): "Carte du processus mise à jour avec Photo contextuelle et Montage légendé, à installer séparément.",
    ("linkedin-comment-writer", "0.1.0-preview.37"): "Carte du processus mise à jour avec Photo contextuelle et Montage légendé, à installer séparément.",
    ("linkedin-hook-generator", "0.1.0-preview.37"): "Carte du processus mise à jour avec Photo contextuelle et Montage légendé, à installer séparément.",
    ("linkedin-image-finder", "0.1.0-preview.37"): "Ajoute Photo contextuelle aux types et Montage légendé aux sources de mèmes avec Visages humains.",
    ("linkedin-image-infographic", "0.1.0-preview.37"): "Carte du processus mise à jour avec Photo contextuelle et Montage légendé, à installer séparément.",
    ("linkedin-image-meme", "0.1.0-preview.37"): "Propose Montage légendé et Visages humains avec un tableau par source et contrôle des droits.",
    ("linkedin-image-meme-caption", "0.1.0-preview.37"): "Compose une photo avec sa légende ou deux lignes de contraste sous un titre.",
    ("linkedin-image-meme-human", "0.1.0-preview.37"): "Compare deux expressions de la même personne avec vérification des droits. Carte des nouveaux visuels mise à jour.",
    ("linkedin-image-meme-imgflip", "0.1.0-preview.37"): "Carte du processus mise à jour avec Photo contextuelle et Montage légendé, à installer séparément.",
    ("linkedin-image-meme-programmerhumor", "0.1.0-preview.37"): "Carte du processus mise à jour avec Photo contextuelle et Montage légendé, à installer séparément.",
    ("linkedin-image-photo", "0.1.0-preview.37"): "Cherche une photo réelle sans légende en lien avec le post, directement ou depuis Image Finder.",
    ("linkedin-onboarding", "0.1.0-preview.37"): "Carte du processus mise à jour avec Photo contextuelle et Montage légendé, à installer séparément.",
    ("linkedin-performance-review", "0.1.0-preview.37"): "Carte du processus mise à jour avec Photo contextuelle et Montage légendé, à installer séparément.",
    ("linkedin-post-analyzer", "0.1.0-preview.37"): "Carte du processus mise à jour avec Photo contextuelle et Montage légendé, à installer séparément.",
    ("linkedin-post-compare-top", "0.1.0-preview.37"): "Carte du processus mise à jour avec Photo contextuelle et Montage légendé, à installer séparément.",
    ("linkedin-post-writer", "0.1.0-preview.37"): "La forme suit les faits sans changer votre voix. Le dialogue peut revenir sans inventer de répliques. Carte des nouveaux visuels mise à jour.",
    ("linkedin-post-writer-from-image", "0.1.0-preview.37"): "Carte du processus mise à jour avec Photo contextuelle et Montage légendé, à installer séparément.",
    ("linkedin-post-writer-sales", "0.1.0-preview.37"): "Carte du processus mise à jour avec Photo contextuelle et Montage légendé, à installer séparément.",
    ("linkedin-preferences", "0.1.0-preview.37"): "Carte du processus mise à jour avec Photo contextuelle et Montage légendé, à installer séparément.",
    ("linkedin-profile-optimizer", "0.1.0-preview.37"): "Carte du processus mise à jour avec Photo contextuelle et Montage légendé, à installer séparément.",
    ("linkedin-takeaway-line", "0.1.0-preview.37"): "Carte du processus mise à jour avec Photo contextuelle et Montage légendé, à installer séparément.",
    ("linkedin-topic-finder", "0.1.0-preview.37"): "Carte du processus mise à jour avec Photo contextuelle et Montage légendé, à installer séparément.",
    ("linkedin-angle-finder", "0.1.0-preview.36"): "Carte du processus mise à jour avec la source de mèmes Visages humains, à installer séparément.",
    ("linkedin-comment-writer", "0.1.0-preview.36"): "Carte du processus mise à jour avec la source de mèmes Visages humains, à installer séparément.",
    ("linkedin-hook-generator", "0.1.0-preview.36"): "Carte du processus mise à jour avec la source de mèmes Visages humains, à installer séparément.",
    ("linkedin-image-finder", "0.1.0-preview.36"): "Propose Visages humains parmi les sources de mèmes sans redemander les choix déjà faits.",
    ("linkedin-image-infographic", "0.1.0-preview.36"): "Carte du processus mise à jour avec la source de mèmes Visages humains, à installer séparément.",
    ("linkedin-image-meme", "0.1.0-preview.36"): "Ajoute Visages humains aux sources au choix avec galerie avant les boutons et contrôle des droits.",
    ("linkedin-image-meme-human", "0.1.0-preview.36"): "Compare deux expressions de la même personne dans une galerie privée et exige des droits vérifiés avant utilisation.",
    ("linkedin-image-meme-imgflip", "0.1.0-preview.36"): "Carte du processus mise à jour avec la source de mèmes Visages humains, à installer séparément.",
    ("linkedin-image-meme-programmerhumor", "0.1.0-preview.36"): "Carte du processus mise à jour avec la source de mèmes Visages humains, à installer séparément.",
    ("linkedin-onboarding", "0.1.0-preview.36"): "Carte du processus mise à jour avec la source de mèmes Visages humains, à installer séparément.",
    ("linkedin-performance-review", "0.1.0-preview.36"): "Carte du processus mise à jour avec la source de mèmes Visages humains, à installer séparément.",
    ("linkedin-post-analyzer", "0.1.0-preview.36"): "Carte du processus mise à jour avec la source de mèmes Visages humains, à installer séparément.",
    ("linkedin-post-compare-top", "0.1.0-preview.36"): "Carte du processus mise à jour avec la source de mèmes Visages humains, à installer séparément.",
    ("linkedin-post-writer", "0.1.0-preview.36"): "La forme suit les faits sans changer votre voix. Le dialogue peut revenir sans inventer de répliques. Carte du processus mise à jour avec la source de mèmes Visages humains, à installer séparément.",
    ("linkedin-post-writer-from-image", "0.1.0-preview.36"): "Carte du processus mise à jour avec la source de mèmes Visages humains, à installer séparément.",
    ("linkedin-post-writer-sales", "0.1.0-preview.36"): "Carte du processus mise à jour avec la source de mèmes Visages humains, à installer séparément.",
    ("linkedin-preferences", "0.1.0-preview.36"): "Carte du processus mise à jour avec la source de mèmes Visages humains, à installer séparément.",
    ("linkedin-profile-optimizer", "0.1.0-preview.36"): "Carte du processus mise à jour avec la source de mèmes Visages humains, à installer séparément.",
    ("linkedin-takeaway-line", "0.1.0-preview.36"): "Carte du processus mise à jour avec la source de mèmes Visages humains, à installer séparément.",
    ("linkedin-topic-finder", "0.1.0-preview.36"): "Carte du processus mise à jour avec la source de mèmes Visages humains, à installer séparément.",
    ("linkedin-topic-finder", "0.1.0-preview.35"): "Suzie explique quel sujet ouvre le mieux la discussion et distingue une conviction mise à l'épreuve d'un simple doublon.",
    ("linkedin-post-writer", "0.1.0-preview.17"): "Choix de l'histoire et de la forme, voix et postures, matière sourcée quand la scène n'est pas confirmée. Signale l'absence de phrase à emporter.",
    ("linkedin-hook-generator", "0.1.0-preview.17"): "Choix avec l'outil de question natif.",
    ("linkedin-image-finder", "0.1.0-preview.17"): "Choix du type d'image (mème, infographie, image générée) puis routage vers le spécialiste. Meme Finder s'appelle désormais Image Meme : installez son ZIP depuis la release preview.17.",
    ("linkedin-image-finder", "0.1.0-preview.18"): "Découpage automatique en cases selon les temps du post, chute dans la dernière case, propositions toujours en tableau avec miniature ou maquette.",
    ("linkedin-image-finder", "0.1.0-preview.19"): "Demande la source du mème (Imgflip, ProgrammerHumor ou les deux), propose d'enregistrer le post et l'image en brouillon BarakaSocial à la fin. Connaît tout le processus BarakaSocial et propose l'étape suivante à la fin, avec l'outil de question natif du client (un bloc par décision).",
    ("linkedin-post-writer", "0.1.0-preview.19"): "Nouvelle entrée « post déjà écrit » : verdict en tableau (faits vrais, qui parle, chute, phrase à emporter) puis étapes suivantes. Connaît tout le processus BarakaSocial et propose l'étape suivante à la fin, avec l'outil de question natif du client (un bloc par décision).",
    ("linkedin-hook-generator", "0.1.0-preview.19"): "Connaît tout le processus BarakaSocial et propose l'étape suivante à la fin, avec l'outil de question natif du client (un bloc par décision).",
    ("linkedin-topic-finder", "0.1.0-preview.19"): "Connaît tout le processus BarakaSocial et propose l'étape suivante à la fin, avec l'outil de question natif du client (un bloc par décision).",
    ("linkedin-post-analyzer", "0.1.0-preview.19"): "Peut proposer d'enregistrer le post en brouillon après accord. Connaît tout le processus BarakaSocial et propose l'étape suivante à la fin, avec l'outil de question natif du client (un bloc par décision).",
    ("linkedin-profile-optimizer", "0.1.0-preview.19"): "Connaît tout le processus BarakaSocial et propose l'étape suivante à la fin, avec l'outil de question natif du client (un bloc par décision).",
    ("linkedin-topic-finder", "0.1.0-preview.23"): "Carte du processus à jour avec le nouveau skill Comment Writer, qui écrit le premier commentaire sous ton post (à installer à part).",
    ("linkedin-hook-generator", "0.1.0-preview.23"): "Carte du processus à jour avec le nouveau skill Comment Writer, qui écrit le premier commentaire sous ton post (à installer à part).",
    ("linkedin-post-analyzer", "0.1.0-preview.23"): "Carte du processus à jour avec le nouveau skill Comment Writer, qui écrit le premier commentaire sous ton post (à installer à part).",
    ("linkedin-profile-optimizer", "0.1.0-preview.23"): "Carte du processus à jour avec le nouveau skill Comment Writer, qui écrit le premier commentaire sous ton post (à installer à part).",
    ("linkedin-image-finder", "0.1.0-preview.23"): "Carte du processus à jour avec le nouveau skill Comment Writer, qui écrit le premier commentaire sous ton post (à installer à part).",
    ("linkedin-post-writer", "0.1.0-preview.23"): "Propose, une fois le post écrit, d'en écrire le premier commentaire avec le nouveau skill Comment Writer (à installer à part).",
    ("linkedin-topic-finder", "0.1.0-preview.22"): "Les posts s'affichent en blocs de code copiables (le titre au-dessus, le post seul dans le bloc) et, pour comparer plusieurs versions dans Hermes, côte à côte avec un bouton Copier.",
    ("linkedin-hook-generator", "0.1.0-preview.22"): "Les posts s'affichent en blocs de code copiables (le titre au-dessus, le post seul dans le bloc) et, pour comparer plusieurs versions dans Hermes, côte à côte avec un bouton Copier.",
    ("linkedin-post-writer", "0.1.0-preview.22"): "Aiguille vers le nouveau skill Post Writer From Image quand tu veux un post à partir d'une image (mème, capture, photo), à installer à part. Les posts s'affichent en blocs de code copiables (le titre au-dessus, le post seul dans le bloc) et, pour comparer plusieurs versions dans Hermes, côte à côte avec un bouton Copier.",
    ("linkedin-post-analyzer", "0.1.0-preview.22"): "Les posts s'affichent en blocs de code copiables (le titre au-dessus, le post seul dans le bloc) et, pour comparer plusieurs versions dans Hermes, côte à côte avec un bouton Copier.",
    ("linkedin-profile-optimizer", "0.1.0-preview.22"): "Les posts s'affichent en blocs de code copiables (le titre au-dessus, le post seul dans le bloc) et, pour comparer plusieurs versions dans Hermes, côte à côte avec un bouton Copier.",
    ("linkedin-image-finder", "0.1.0-preview.22"): "Carte du processus à jour avec le nouveau skill Post Writer From Image (partir d'une image pour écrire le post). Les posts s'affichent en blocs de code copiables (le titre au-dessus, le post seul dans le bloc) et, pour comparer plusieurs versions dans Hermes, côte à côte avec un bouton Copier.",
    ("linkedin-topic-finder", "0.1.0-preview.20"): "Un sujet « opportunités » part de la situation du lecteur et s'écrit avec le nouveau skill Post Writer Sales (post de vente en 5 temps). Connaît l'onboarding au fil de l'eau : quand une section du profil manque (qui je suis, ma cible, mes preuves, mon offre), propose de la remplir dans la conversation en 3 questions puis reprend la tâche là où elle s'était arrêtée. Sinon il continue sans et dit ce qui sera plus faible.",
    ("linkedin-hook-generator", "0.1.0-preview.20"): "Connaît l'onboarding au fil de l'eau : quand une section du profil manque (qui je suis, ma cible, mes preuves, mon offre), propose de la remplir dans la conversation en 3 questions puis reprend la tâche là où elle s'était arrêtée. Sinon il continue sans et dit ce qui sera plus faible.",
    ("linkedin-post-writer", "0.1.0-preview.21"): "Cherche le pourquoi du post (une scène vue ou vécue) et le note dans la fiche, dit ou à deviner ; pose une question facultative s'il manque, n'en fait jamais ton produit. Quand ta matière contient un fait vécu, il l'ouvre au passé puis tire la leçon au présent, fait agir une vraie personne et évite le conseil abstrait au lecteur. Le « pourquoi maintenant » devient facultatif.",
    ("linkedin-post-analyzer", "0.1.0-preview.21"): "Ajoute, à côté du score et sans le changer, des avertissements tirés de tes meilleurs posts : aucun pourquoi (même à deviner), un pourquoi qui est ton produit, un propos abstrait où personne n'agit, un conseil abstrait donné au lecteur.",
    ("linkedin-post-writer", "0.1.0-preview.20"): "Devient aiguilleur : un post de vente ou d'opportunité est confié au nouveau skill Post Writer Sales (histoire humaine vraie en tension, pourquoi, transformation, preuve, offre avec prix et lien), à installer à part. Post Writer Sales part d'une fiche d'offre, choisit un angle et un type de post de vente puis propose d'enregistrer les versions et de chercher une image. Connaît l'onboarding au fil de l'eau : quand une section du profil manque (qui je suis, ma cible, mes preuves, mon offre), propose de la remplir dans la conversation en 3 questions puis reprend la tâche là où elle s'était arrêtée. Sinon il continue sans et dit ce qui sera plus faible.",
    ("linkedin-post-analyzer", "0.1.0-preview.20"): "Connaît l'onboarding au fil de l'eau : quand une section du profil manque (qui je suis, ma cible, mes preuves, mon offre), propose de la remplir dans la conversation en 3 questions puis reprend la tâche là où elle s'était arrêtée. Sinon il continue sans et dit ce qui sera plus faible.",
    ("linkedin-profile-optimizer", "0.1.0-preview.20"): "Connaît l'onboarding au fil de l'eau : quand une section du profil manque (qui je suis, ma cible, mes preuves, mon offre), propose de la remplir dans la conversation en 3 questions puis reprend la tâche là où elle s'était arrêtée. Sinon il continue sans et dit ce qui sera plus faible.",
    ("linkedin-image-finder", "0.1.0-preview.20"): "Carte du processus à jour : l'onboarding du profil (qui je suis, ma cible, mes preuves, mon offre) devient l'étape 0, jamais obligatoire. Sources du mème en choix multiple (ProgrammerHumor en premier, Imgflip), nombre de propositions par source. Tableau des propositions affiché dans le chat : regarde, dis go, puis choisis.",
    ("linkedin-post-writer", "0.1.0-preview.25"): "Parcours verrouillé étape par étape (« Étape n/N »), tes décisions demandées avec l'outil de question natif, boucles pour revenir au texte, à l'histoire ou à la forme. Mise en forme lisible contrôlée (une phrase par ligne, texte aéré) et relecture avant de te montrer le post. Demande toujours « un post ou des versions ? ».",
    ("linkedin-post-analyzer", "0.1.0-preview.25"): "Parcours verrouillé étape par étape. Après l'enregistrement du brouillon : image puis premier commentaire, ou arrêt. Rend toujours la main au skill qui l'a appelé.",
    ("linkedin-image-finder", "0.1.0-preview.25"): "Parcours verrouillé étape par étape. Rend toujours la main au skill qui l'a appelé, même si tu t'arrêtes ou changes de type d'image. L'image s'attache au brouillon déjà enregistré.",
    ("linkedin-profile-optimizer", "0.1.0-preview.25"): "Parcours verrouillé étape par étape, étape suivante toujours demandée avec l'outil de question natif.",
    ("linkedin-topic-finder", "0.1.0-preview.25"): "Carte du processus à jour : enregistrement, puis image attachée au brouillon, puis premier commentaire.",
    ("linkedin-hook-generator", "0.1.0-preview.25"): "Carte du processus à jour : enregistrement, puis image attachée au brouillon, puis premier commentaire.",
    ("linkedin-hook-generator", "0.1.0-preview.26"): "Parcours verrouillé étape par étape : dit d'abord si le post est assez fort (sinon propose des angles), demande combien d'accroches et quels types, classe le top 3 avec le risque de promesse non tenue, puis greffe l'accroche choisie sur ton post avant enregistrement, image et premier commentaire.",
    ("linkedin-post-writer", "0.1.0-preview.26"): "Nouvelle forme à tester : l'histoire avec révélation tardive. La question de l'enregistrement est posée seule, avant celle de l'image.",
    ("linkedin-post-analyzer", "0.1.0-preview.26"): "Juge la promesse de l'ouverture : la question laissée ouverte, ce que chaque bloc apporte et où le post y répond.",
    ("linkedin-image-finder", "0.1.0-preview.26"): "Nettoie seulement les fichiers temporaires de la recherche si tu annules, sans toucher à l'image déjà attachée ni au post.",
    ("linkedin-profile-optimizer", "0.1.0-preview.26"): "Carte du processus à jour, Hook Generator verrouillé.",
    ("linkedin-topic-finder", "0.1.0-preview.26"): "Carte du processus à jour, Hook Generator verrouillé.",
    ("linkedin-post-writer", "0.1.0-preview.27"): "Cherche l'angle avant l'histoire (avec Angle Finder), écrit et relit avec la grille du lecteur, raconte l'action au passé composé ou au présent de narration et met l'émotion au centre de la fiche.",
    ("linkedin-post-analyzer", "0.1.0-preview.27"): "L'émotion visée et son fait sont au centre de l'analyse. Les questions dans Codex passent par la question asynchrone quand elle est disponible.",
    ("linkedin-hook-generator", "0.1.0-preview.27"): "Nouveau type à tester, la promesse chiffrée, et deux contrôles sur chaque accroche : qui se reconnaît et ce qu'on gagne à lire la suite.",
    ("linkedin-topic-finder", "0.1.0-preview.27"): "Les questions dans Codex passent par la question asynchrone quand elle est disponible ; une réponse qui revient seule ne vaut pas choix.",
    ("linkedin-profile-optimizer", "0.1.0-preview.27"): "Les questions de la bannière nomment l'outil de question de chaque client, la question asynchrone de Codex comprise.",
    ("linkedin-image-finder", "0.1.0-preview.27"): "Les questions dans Codex passent par la question asynchrone quand elle est disponible, à chaque étape du parcours.",
    ("linkedin-hook-generator", "0.1.0-preview.28"): "Dans Codex, les questions passent d'abord par request_user_input, qui attend ta réponse ; la question asynchrone ne sert plus qu'en repli, avec la question recopiée dans le dernier message pour ne jamais la perdre.",
    ("linkedin-post-analyzer", "0.1.0-preview.28"): "Dans Codex, les questions passent d'abord par request_user_input, qui attend ta réponse ; la question asynchrone ne sert plus qu'en repli, avec la question recopiée dans le dernier message pour ne jamais la perdre.",
    ("linkedin-post-writer", "0.1.0-preview.28"): "Dans Codex, les questions passent d'abord par request_user_input, qui attend ta réponse ; la question asynchrone ne sert plus qu'en repli, avec la question recopiée dans le dernier message pour ne jamais la perdre.",
    ("linkedin-profile-optimizer", "0.1.0-preview.28"): "Dans Codex, les questions passent d'abord par request_user_input, qui attend ta réponse ; la question asynchrone ne sert plus qu'en repli, avec la question recopiée dans le dernier message pour ne jamais la perdre.",
    ("linkedin-topic-finder", "0.1.0-preview.28"): "Dans Codex, les questions passent d'abord par request_user_input, qui attend ta réponse ; la question asynchrone ne sert plus qu'en repli, avec la question recopiée dans le dernier message pour ne jamais la perdre.",
    ("linkedin-image-finder", "0.1.0-preview.28"): "Dans Codex, les questions passent d'abord par request_user_input, qui attend ta réponse ; la question asynchrone ne sert plus qu'en repli, avec la question recopiée dans le dernier message pour ne jamais la perdre.",
    ("linkedin-hook-generator", "0.1.0-preview.29"): "Chaque réponse montre le fil des étapes (faites, sautées, en cours, à venir), et la fin du parcours écrit en clair les suites possibles avant de poser la question ; « go » ouvre la carte de choix, il ne choisit jamais à ta place.",
    ("linkedin-post-analyzer", "0.1.0-preview.29"): "Chaque réponse montre le fil des étapes (faites, sautées, en cours, à venir), et la fin du parcours écrit en clair les suites possibles avant de poser la question ; « go » ouvre la carte de choix, il ne choisit jamais à ta place.",
    ("linkedin-post-writer", "0.1.0-preview.29"): "Chaque réponse montre le fil des étapes (faites, sautées, en cours, à venir), et la fin du parcours écrit en clair les suites possibles avant de poser la question ; « go » ouvre la carte de choix, il ne choisit jamais à ta place.",
    ("linkedin-profile-optimizer", "0.1.0-preview.29"): "Chaque réponse montre le fil des étapes (faites, sautées, en cours, à venir), et la fin du parcours écrit en clair les suites possibles avant de poser la question ; « go » ouvre la carte de choix, il ne choisit jamais à ta place.",
    ("linkedin-topic-finder", "0.1.0-preview.29"): "Chaque réponse montre le fil des étapes (faites, sautées, en cours, à venir), et la fin du parcours écrit en clair les suites possibles avant de poser la question ; « go » ouvre la carte de choix, il ne choisit jamais à ta place.",
    ("linkedin-image-finder", "0.1.0-preview.29"): "Chaque réponse montre le fil des étapes (faites, sautées, en cours, à venir), et la fin du parcours écrit en clair les suites possibles avant de poser la question ; « go » ouvre la carte de choix, il ne choisit jamais à ta place.",
    ("linkedin-hook-generator", "0.1.0-preview.30"): "Chaque skill embarque sa carte (references/flow-map.md) : ses étapes, ses boucles, ses suites et sa place parmi les autres skills, en diagramme d'états, pour que l'agent sache où il en est et ce qui peut venir après.",
    ("linkedin-post-analyzer", "0.1.0-preview.30"): "Chaque skill embarque sa carte (references/flow-map.md) : ses étapes, ses boucles, ses suites et sa place parmi les autres skills, en diagramme d'états, pour que l'agent sache où il en est et ce qui peut venir après.",
    ("linkedin-post-writer", "0.1.0-preview.30"): "Chaque skill embarque sa carte (references/flow-map.md) : ses étapes, ses boucles, ses suites et sa place parmi les autres skills, en diagramme d'états, pour que l'agent sache où il en est et ce qui peut venir après.",
    ("linkedin-profile-optimizer", "0.1.0-preview.30"): "Chaque skill embarque sa carte (references/flow-map.md) : ses étapes, ses boucles, ses suites et sa place parmi les autres skills, en diagramme d'états, pour que l'agent sache où il en est et ce qui peut venir après.",
    ("linkedin-image-finder", "0.1.0-preview.30"): "Chaque skill embarque sa carte (references/flow-map.md) : ses étapes, ses boucles, ses suites et sa place parmi les autres skills, en diagramme d'états, pour que l'agent sache où il en est et ce qui peut venir après.",
    ("linkedin-hook-generator", "0.1.0-preview.31"): "Les suites de fin de parcours sont déclarées et contrôlées dans chaque skill : écrites en fin de message, choisies par numéro ou par tes mots ; « go » ouvre la carte de choix, et toute autre suite est refusée.",
    ("linkedin-post-analyzer", "0.1.0-preview.31"): "Les suites de fin de parcours sont déclarées et contrôlées dans chaque skill : écrites en fin de message, choisies par numéro ou par tes mots ; « go » ouvre la carte de choix, et toute autre suite est refusée.",
    ("linkedin-post-writer", "0.1.0-preview.31"): "Les suites de fin de parcours sont déclarées et contrôlées dans chaque skill : écrites en fin de message, choisies par numéro ou par tes mots ; « go » ouvre la carte de choix, et toute autre suite est refusée.",
    ("linkedin-profile-optimizer", "0.1.0-preview.31"): "Les suites de fin de parcours sont déclarées et contrôlées dans chaque skill : écrites en fin de message, choisies par numéro ou par tes mots ; « go » ouvre la carte de choix, et toute autre suite est refusée.",
    ("linkedin-image-finder", "0.1.0-preview.31"): "Les suites de fin de parcours sont déclarées et contrôlées dans chaque skill : écrites en fin de message, choisies par numéro ou par tes mots ; « go » ouvre la carte de choix, et toute autre suite est refusée.",
    ("linkedin-hook-generator", "0.1.0-preview.32"): "Nouveau dans l'équipe : Précilia (linkedin-preferences) retient tes préférences d'écriture, règle par règle et seulement après ta validation ; les skills d'écriture te la proposent quand tu dis une préférence ou corriges la forme de leur texte, puis appliquent tes règles d'office.",
    ("linkedin-post-analyzer", "0.1.0-preview.32"): "Nouveau dans l'équipe : Précilia (linkedin-preferences) retient tes préférences d'écriture, règle par règle et seulement après ta validation ; les skills d'écriture te la proposent quand tu dis une préférence ou corriges la forme de leur texte, puis appliquent tes règles d'office.",
    ("linkedin-post-writer", "0.1.0-preview.32"): "Nouveau dans l'équipe : Précilia (linkedin-preferences) retient tes préférences d'écriture, règle par règle et seulement après ta validation ; les skills d'écriture te la proposent quand tu dis une préférence ou corriges la forme de leur texte, puis appliquent tes règles d'office.",
    ("linkedin-profile-optimizer", "0.1.0-preview.32"): "Nouveau dans l'équipe : Précilia (linkedin-preferences) retient tes préférences d'écriture, règle par règle et seulement après ta validation ; les skills d'écriture te la proposent quand tu dis une préférence ou corriges la forme de leur texte, puis appliquent tes règles d'office.",
    ("linkedin-topic-finder", "0.1.0-preview.32"): "Nouveau dans l'équipe : Précilia (linkedin-preferences) retient tes préférences d'écriture, règle par règle et seulement après ta validation ; les skills d'écriture te la proposent quand tu dis une préférence ou corriges la forme de leur texte, puis appliquent tes règles d'office.",
    ("linkedin-image-finder", "0.1.0-preview.32"): "Nouveau dans l'équipe : Précilia (linkedin-preferences) retient tes préférences d'écriture, règle par règle et seulement après ta validation ; les skills d'écriture te la proposent quand tu dis une préférence ou corriges la forme de leur texte, puis appliquent tes règles d'office.",
    ("linkedin-post-writer", "0.1.0-preview.33"): "Relit l'ouverture et le paragraphe suivant ensemble pour que la suite garde quelque chose à découvrir ; les préférences tirées d'un seul auteur deviennent des réglages par défaut que ton playbook remplace.",
    ("linkedin-post-analyzer", "0.1.0-preview.33"): "Les alertes (pourquoi, espoir, outil ou lien) sont des réglages par défaut que ton playbook remplace quand il dit autre chose.",
    ("linkedin-hook-generator", "0.1.0-preview.33"): "La scène vécue en premier et le contre-pied marqué risqué deviennent des réglages par défaut : ton playbook les remplace dès qu'il a tes propres résultats.",
    ("linkedin-topic-finder", "0.1.0-preview.33"): "Version alignée sur les autres skills, sans changement de comportement.",
    ("linkedin-profile-optimizer", "0.1.0-preview.33"): "Version alignée sur les autres skills, sans changement de comportement.",
    ("linkedin-image-finder", "0.1.0-preview.33"): "Les ordres de préférence des mèmes et le style des infographies deviennent des réglages par défaut que ton playbook visuel remplace.",
    ("linkedin-angle-finder", "0.1.0-preview.34"): "Vérifie maintenant ses mises à jour tout seul : quand une nouvelle version sort, il te la propose après ton travail, et rien ne s'installe sans ton accord.",
    ("linkedin-comment-writer", "0.1.0-preview.34"): "Vérifie maintenant ses mises à jour tout seul : quand une nouvelle version sort, il te la propose après ton travail, et rien ne s'installe sans ton accord.",
    ("linkedin-image-infographic", "0.1.0-preview.34"): "Vérifie maintenant ses mises à jour tout seul : quand une nouvelle version sort, il te la propose après ton travail, et rien ne s'installe sans ton accord.",
    ("linkedin-image-meme", "0.1.0-preview.34"): "Vérifie maintenant ses mises à jour tout seul : quand une nouvelle version sort, il te la propose après ton travail, et rien ne s'installe sans ton accord.",
    ("linkedin-image-meme-imgflip", "0.1.0-preview.34"): "Vérifie maintenant ses mises à jour tout seul : quand une nouvelle version sort, il te la propose après ton travail, et rien ne s'installe sans ton accord.",
    ("linkedin-image-meme-programmerhumor", "0.1.0-preview.34"): "Vérifie maintenant ses mises à jour tout seul : quand une nouvelle version sort, il te la propose après ton travail, et rien ne s'installe sans ton accord.",
    ("linkedin-onboarding", "0.1.0-preview.34"): "Vérifie maintenant ses mises à jour tout seul : quand une nouvelle version sort, il te la propose après ton travail, et rien ne s'installe sans ton accord.",
    ("linkedin-performance-review", "0.1.0-preview.34"): "Vérifie maintenant ses mises à jour tout seul : quand une nouvelle version sort, il te la propose après ton travail, et rien ne s'installe sans ton accord.",
    ("linkedin-post-compare-top", "0.1.0-preview.34"): "Vérifie maintenant ses mises à jour tout seul : quand une nouvelle version sort, il te la propose après ton travail, et rien ne s'installe sans ton accord.",
    ("linkedin-post-writer-from-image", "0.1.0-preview.34"): "Vérifie maintenant ses mises à jour tout seul : quand une nouvelle version sort, il te la propose après ton travail, et rien ne s'installe sans ton accord.",
    ("linkedin-post-writer-sales", "0.1.0-preview.34"): "Vérifie maintenant ses mises à jour tout seul : quand une nouvelle version sort, il te la propose après ton travail, et rien ne s'installe sans ton accord.",
    ("linkedin-preferences", "0.1.0-preview.34"): "Vérifie maintenant ses mises à jour tout seul : quand une nouvelle version sort, il te la propose après ton travail, et rien ne s'installe sans ton accord.",
    ("linkedin-takeaway-line", "0.1.0-preview.34"): "Vérifie maintenant ses mises à jour tout seul : quand une nouvelle version sort, il te la propose après ton travail, et rien ne s'installe sans ton accord.",
    ("linkedin-post-writer", "0.1.0-preview.34"): "Version alignée sur les autres skills, sans changement de comportement.",
    ("linkedin-post-analyzer", "0.1.0-preview.34"): "Version alignée sur les autres skills, sans changement de comportement.",
    ("linkedin-hook-generator", "0.1.0-preview.34"): "Version alignée sur les autres skills, sans changement de comportement.",
    ("linkedin-topic-finder", "0.1.0-preview.34"): "Version alignée sur les autres skills, sans changement de comportement.",
    ("linkedin-profile-optimizer", "0.1.0-preview.34"): "Version alignée sur les autres skills, sans changement de comportement.",
    ("linkedin-image-finder", "0.1.0-preview.34"): "Version alignée sur les autres skills, sans changement de comportement.",
}


def build(previous, archives, verify_published=False):
    return build_family(previous, archives, verify_published, SKILLS, read_identity, validate_catalog, unpack)


def build_family(previous, archives, verify_published, skills, read_identity, validate_catalog, unpack):
    """Add each skill's current version to a copy of previous, checked with that family's helper."""
    result = json.loads(json.dumps(previous))
    for name in skills:
        version = read_identity(ROOT / "skills" / name)[1]
        archive_path = archives / f"{name}.zip"
        data = archive_path.read_bytes()
        with zipfile.ZipFile(archive_path) as archive:
            files = {str(Path(path).relative_to(name)): digest(archive.read(path))
                     for path in archive.namelist()}
        release = {"url": f"{REPOSITORY}/releases/download/v{version}/{name}.zip",
                   "sha256": digest(data), "files": files,
                   "notes": RELEASE_NOTES.get((name, version), DEFAULT_NOTES)}
        item = result["skills"].setdefault(name, {"releases": {}})
        existing = item["releases"].get(version)
        if existing and (existing["sha256"] != release["sha256"] or existing["files"] != files):
            raise ValueError("Never overwrite an existing release: " + name + " " + version)
        if existing:
            release = existing
        with tempfile.TemporaryDirectory() as folder:
            unpack(data, name, version, release, Path(folder))
        if verify_published and digest(fetch(release["url"])) != release["sha256"]:
            raise ValueError("Published ZIP differs from local ZIP: " + name)
        item["releases"][version] = release
        item["latest"] = version
    return validate_catalog(result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previous", type=Path, default=ROOT / "updates.json")
    parser.add_argument("--archives", type=Path, default=ROOT / "dist")
    parser.add_argument("--output", type=Path, default=ROOT / "dist/updates.json")
    parser.add_argument("--verify-published", action="store_true")
    args = parser.parse_args()
    previous = json.loads(args.previous.read_text())
    if args.output.resolve() == (ROOT / "updates.json").resolve() and not args.verify_published:
        parser.error("Updating the public catalog requires --verify-published")
    result = build(previous, args.archives, args.verify_published)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(args.output)
