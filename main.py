from fonctions import ajouter, afficher, terminer, supprimer, charger, sauvegarder


def main():
    taches = charger()
    while True:
        print("\n1. Ajouter  2. Afficher  3. Terminer  4. Supprimer  0. Quitter")
        choix = input("Choix : ")
        if choix == "1":
            if not ajouter(taches, input("Titre : ")):
                print("Titre vide.")
        elif choix == "2":
            afficher(taches)
        elif choix == "3":
            saisie = input("Numéro : ")
            if not (saisie.isdecimal() and terminer(taches, int(saisie))):
                print("Numéro invalide.")
        elif choix == "4":
            saisie = input("Numéro : ")
            if not (saisie.isdecimal() and supprimer(taches, int(saisie))):
                print("Numéro invalide.")
        elif choix == "0":
            sauvegarder(taches)
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()
