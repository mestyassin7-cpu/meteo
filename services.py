"""Opérations sur la collection (utilisées par la console et l'interface)."""
import csv
import unicodedata
from pathlib import Path


def normaliser(texte):
    """'Gabès' et 'gabes' deviennent identiques."""
    decompose = unicodedata.normalize("NFD", texte.casefold())
    return "".join(c for c in decompose if not unicodedata.combining(c)).strip()


def ajouter(collection, fiche):
    """Ajoute la fiche, ou met à jour la ville déjà présente. True si nouvelle."""
    for i, ancienne in enumerate(collection):
        if (ancienne["ville"], ancienne["pays"]) == (fiche["ville"], fiche["pays"]):
            collection[i] = fiche
            return False
    collection.append(fiche)
    return True


def rechercher(collection, mot):
    mot = normaliser(mot)
    return [f for f in collection
            if mot in normaliser(f["ville"]) or mot in normaliser(f["pays"])]


def statistiques(collection):
    if not collection:
        return None
    return {
        "nombre": len(collection),
        "moyenne": sum(f["temperature"] for f in collection) / len(collection),
        "chaude": max(collection, key=lambda f: f["temperature"]),
        "froide": min(collection, key=lambda f: f["temperature"]),
    }


def exporter_csv(collection, chemin=Path(__file__).parent / "data" / "export.csv"):
    champs = ["ville", "pays", "temperature", "humidite", "vent", "date"]
    with open(chemin, "w", newline="", encoding="utf-8-sig") as f:
        sortie = csv.DictWriter(f, fieldnames=champs, extrasaction="ignore")
        sortie.writeheader()
        sortie.writerows(collection)
    return chemin


def formater(f):
    return (f"{f['ville']} ({f['pays']}) : {f['temperature']} °C, "
            f"humidité {f['humidite']} %, vent {f['vent']} km/h [{f['date']}]")
