"""Lecture et écriture de la collection (fichier JSON)."""
import json
import os
from pathlib import Path

FICHIER = Path(__file__).parent / "data" / "collection.json"
CHAMPS = {"ville", "pays", "temperature", "humidite", "vent", "date"}


def charger():
    """Retourne (collection, message_avertissement)."""
    if not FICHIER.exists():
        return [], ""
    try:
        donnees = json.loads(FICHIER.read_text(encoding="utf-8"))
        if not isinstance(donnees, list) or not all(
                isinstance(x, dict) and CHAMPS <= x.keys() for x in donnees):
            raise ValueError("format inattendu")
        return donnees, ""
    except (OSError, ValueError):
        # On garde une copie pour ne pas perdre les données abîmées
        copie = FICHIER.with_suffix(".bak")
        try:
            os.replace(FICHIER, copie)
        except OSError:
            return [], "Fichier de données illisible."
        return [], f"Fichier abîmé, copie gardée dans {copie.name}."


def enregistrer(collection):
    """Écrit la collection. Retourne False en cas d'échec."""
    try:
        FICHIER.parent.mkdir(exist_ok=True)
        temporaire = FICHIER.with_suffix(".tmp")
        temporaire.write_text(
            json.dumps(collection, ensure_ascii=False, indent=2), encoding="utf-8")
        os.replace(temporaire, FICHIER)
        return True
    except OSError:
        return False
