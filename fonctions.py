"""Fonctions de gestion des tâches."""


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
