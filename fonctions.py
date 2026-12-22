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
