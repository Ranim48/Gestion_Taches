taches = []
def ajouter_tache():
    titre = input("Donner le titre de la tâche : ")
    if titre.strip() == "":
        print("Erreur : le titre ne peut pas être vide.")
    else:
        taches.append(titre)
        print("Tâche ajoutée avec succès.")
choix = ""
while choix != "0":
    print("=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche")
    print("0. Quitter")
    choix = input("Votre choix : ")
    if choix == "1":
        ajouter_tache()
    elif choix == "0":
        print("Au revoir !")
    else:
        print("Choix invalide.")
