from fonctions import ajouter, afficher


def main():
    taches = []
    while True:
        print("\n1. Ajouter  2. Afficher  0. Quitter")
        choix = input("Choix : ")
        if choix == "1":
            if not ajouter(taches, input("Titre : ")):
                print("Titre vide.")
        elif choix == "2":
            afficher(taches)
        elif choix == "0":
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()
