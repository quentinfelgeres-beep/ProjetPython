"""Fonctions de gestion des tâches."""

import json
import os

FICHIER = "taches.json"


def charger(chemin=FICHIER):
    """Lit les tâches enregistrées."""
    if not os.path.exists(chemin):
        return []
    with open(chemin, encoding="utf-8") as f:
        return json.load(f)


def sauvegarder(taches, chemin=FICHIER):
    """Enregistre les tâches dans un fichier JSON."""
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(taches, f, ensure_ascii=False, indent=2)


def ajouter(taches, titre):
    """Ajoute une tâche. Refuse un titre vide."""
    titre = titre.strip()
    if not titre:
        return False
    taches.append({"titre": titre, "faite": False})
    return True


def afficher(taches):
    """Affiche la liste numérotée des tâches."""
    if not taches:
        print("Aucune tâche.")
    for numero, tache in enumerate(taches, start=1):
        etat = "x" if tache["faite"] else " "
        print(f"{numero}. [{etat}] {tache['titre']}")


def numero_valide(taches, numero):
    return 1 <= numero <= len(taches)


def terminer(taches, numero):
    """Marque une tâche comme faite."""
    if not numero_valide(taches, numero):
        return False
    taches[numero - 1]["faite"] = True
    return True


def supprimer(taches, numero):
    """Supprime une tâche."""
    if not numero_valide(taches, numero):
        return False
    del taches[numero - 1]
    return True
