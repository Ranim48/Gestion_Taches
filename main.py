taches = []
def ajouter_tache():
    titre = input("Donner le titre de la tâche : ")
    if titre.strip() == "":
        print("Erreur : le titre ne peut pas être vide.")
    else:
        taches.append(titre)
        print("Tâche ajoutée avec succès.")
def afficher_taches():
    if len(taches) == 0:
        print("Aucune tâche disponible.")
    else:
        print("Liste des tâches :")
        for i in range(len(taches)):
            print(i + 1, "-", taches[i])
choix = ""
while choix != "0":
    print("=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("0. Quitter")
    choix = input("Votre choix : ")
    if choix == "1":
        ajouter_tache()
    elif choix == "2":
        afficher_taches()
    elif choix == "0":
        print("Au revoir !")
    else:
        print("Choix invalide.")