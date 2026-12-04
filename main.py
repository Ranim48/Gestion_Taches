import json

FICHIER = "taches.json"
A_FAIRE = "À faire"
TERMINEE = "Terminée"

def charger(fichier=FICHIER):
    try:
        with open(fichier, "r", encoding="utf-8") as f:
            donnees = json.load(f)
        return [
            {"titre": str(t["titre"]), "etat": t.get("etat", A_FAIRE)}
            for t in donnees
        ]
    except FileNotFoundError:
        return []
    except (json.JSONDecodeError, KeyError, TypeError):
        print("Fichier de sauvegarde illisible : démarrage avec une liste vide.")
        return []


def sauvegarder(taches, fichier=FICHIER):
    try:
        with open(fichier, "w", encoding="utf-8") as f:
            json.dump(taches, f, ensure_ascii=False, indent=2)
    except OSError:
        print("Erreur : impossible d'enregistrer le fichier.")


def demander_numero(taches, message):
    if not taches:
        print("Aucune tâche pour le moment.")
        return None
    saisie = input(message).strip()
    try:
        numero = int(saisie)
    except ValueError:
        print("Veuillez saisir un numéro valide (un nombre entier).")
        return None
    if numero < 1 or numero > len(taches):
        print(f"Il n'existe pas de tâche numéro {numero}.")
        return None
    return numero - 1


def afficher_ligne(numero, tache):
    print(f"{numero}. [{tache['etat']}] {tache['titre']}")


# ---------- Fonctionnalités ----------

def ajouter(taches):
    titre = input("Titre de la nouvelle tâche : ").strip()
    if not titre:
        print("Le titre ne peut pas être vide.")
        return
    taches.append({"titre": titre, "etat": A_FAIRE})
    print("Tâche ajoutée.")


def afficher(taches):
    if not taches:
        print("Aucune tâche pour le moment.")
        return
    for i, tache in enumerate(taches, start=1):
        afficher_ligne(i, tache)


def rechercher(taches):
    mot = input("Mot à rechercher : ").strip().lower()
    if not mot:
        print("Veuillez saisir un mot.")
        return
    trouvees = [
        (i, t) for i, t in enumerate(taches, start=1) if mot in t["titre"].lower()
    ]
    if not trouvees:
        print("Aucune tâche ne correspond.")
        return
    for i, tache in trouvees:
        afficher_ligne(i, tache)


def modifier(taches):
    afficher(taches)
    indice = demander_numero(taches, "Numéro de la tâche à modifier : ")
    if indice is None:
        return
    nouveau = input("Nouveau titre : ").strip()
    if not nouveau:
        print("Le titre ne peut pas être vide ; modification annulée.")
        return
    taches[indice]["titre"] = nouveau
    print("Tâche modifiée.")


def supprimer(taches):
    afficher(taches)
    indice = demander_numero(taches, "Numéro de la tâche à supprimer : ")
    if indice is None:
        return
    confirmation = input(
        f"Supprimer « {taches[indice]['titre']} » ? (o/n) : "
    ).strip().lower()
    if confirmation in ("o", "oui"):
        taches.pop(indice)
        print("Tâche supprimée.")
    else:
        print("Suppression annulée.")


def terminer(taches):
    afficher(taches)
    indice = demander_numero(taches, "Numéro de la tâche à terminer : ")
    if indice is None:
        return
    if taches[indice]["etat"] == TERMINEE:
        print("Cette tâche est déjà terminée.")
        return
    taches[indice]["etat"] = TERMINEE
    print("Tâche marquée comme terminée.")

# Programme principal 
MENU = """
===== GESTIONNAIRE DE TÂCHES (V2) =====
1. Ajouter une tâche
2. Afficher les tâches
3. Rechercher une tâche
4. Modifier une tâche
5. Supprimer une tâche
6. Marquer une tâche comme terminée
7. Quitter
"""

def main():
    taches = charger()
    actions = {
        "1": ajouter,
        "2": afficher,
        "3": rechercher,
        "4": modifier,
        "5": supprimer,
        "6": terminer,
    }
    while True:
        print(MENU)
        choix = input("Votre choix : ").strip()
        if choix == "7":
            sauvegarder(taches)
            print("Tâches enregistrées. Au revoir !")
            break
        action = actions.get(choix)
        if action is None:
            print("Choix invalide, veuillez entrer un nombre entre 1 et 7.")
            continue
        action(taches)
        sauvegarder(taches)


if __name__ == "__main__":
    main()











































