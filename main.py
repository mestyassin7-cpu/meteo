"""Programme principal : menu en console."""
import api
import services
import stockage

MENU = """
===== Météo des villes =====
1. Afficher la collection
2. Ajouter / actualiser une ville
3. Rechercher
4. Supprimer une ville
5. Statistiques
6. Exporter en CSV
0. Quitter
"""


def afficher(liste):
    if not liste:
        print("Aucun élément.")
    for numero, fiche in enumerate(liste, 1):
        print(f"{numero}. {services.formater(fiche)}")


def sauvegarder(collection):
    if not stockage.enregistrer(collection):
        print("Attention : impossible d'enregistrer le fichier.")


def ajouter_ville(collection):
    nom = input("Nom de la ville : ").strip()
    if len(nom) < 2:
        print("Saisie invalide : au moins 2 caractères.")
        return
    try:
        fiche = api.chercher_meteo(nom)
    except api.ErreurAPI as e:
        print("Erreur :", e)
        return
    if fiche is None:
        print("Ville introuvable.")
        return
    print(services.formater(fiche))
    nouvelle = services.ajouter(collection, fiche)
    sauvegarder(collection)
    print("Ville ajoutée." if nouvelle else "Ville mise à jour.")


def supprimer_ville(collection):
    afficher(collection)
    if not collection:
        return
    try:
        numero = int(input("Numéro à supprimer : "))
        if not 1 <= numero <= len(collection):
            raise ValueError
    except ValueError:
        print("Numéro invalide.")
        return
    fiche = collection.pop(numero - 1)
    sauvegarder(collection)
    print(fiche["ville"], "supprimée.")


def main():
    collection, avertissement = stockage.charger()
    if avertissement:
        print(avertissement)
    print(f"{len(collection)} ville(s) chargée(s).")
    while True:
        print(MENU)
        choix = input("Votre choix : ").strip()
        if choix == "1":
            afficher(collection)
        elif choix == "2":
            ajouter_ville(collection)
        elif choix == "3":
            mot = input("Ville ou pays : ").strip()
            if mot:
                afficher(services.rechercher(collection, mot))
            else:
                print("Saisie vide.")
        elif choix == "4":
            supprimer_ville(collection)
        elif choix == "5":
            s = services.statistiques(collection)
            if s is None:
                print("Aucune donnée.")
            else:
                print(f"{s['nombre']} ville(s), moyenne {s['moyenne']:.1f} °C")
                print("La plus chaude :", services.formater(s["chaude"]))
                print("La plus froide :", services.formater(s["froide"]))
        elif choix == "6":
            try:
                print("Exporté dans", services.exporter_csv(collection))
            except OSError:
                print("Export impossible (fichier ouvert ailleurs ?).")
        elif choix == "0":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nAu revoir !")
