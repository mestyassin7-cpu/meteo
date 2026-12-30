"""Accès à l'API Open-Meteo (gratuite, sans clé)."""
import json
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime

GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
METEO_URL = "https://api.open-meteo.com/v1/forecast"


class ErreurAPI(Exception):
    """Problème réseau ou réponse inutilisable."""


def _get_json(url, params):
    adresse = url + "?" + urllib.parse.urlencode(params)
    try:
        with urllib.request.urlopen(adresse, timeout=10) as reponse:
            return json.load(reponse)
    except urllib.error.HTTPError as e:
        raise ErreurAPI(f"Le serveur a répondu avec l'erreur {e.code}.") from e
    except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
        raise ErreurAPI("Pas de connexion au serveur. Vérifiez le réseau.") from e
    except ValueError as e:
        raise ErreurAPI("Réponse illisible (JSON invalide).") from e


def chercher_meteo(nom):
    """Retourne un dictionnaire météo, ou None si la ville est introuvable."""
    geo = _get_json(GEO_URL, {"name": nom, "count": 1, "language": "fr"})
    if not geo.get("results"):
        return None
    lieu = geo["results"][0]
    meteo = _get_json(METEO_URL, {
        "latitude": lieu["latitude"],
        "longitude": lieu["longitude"],
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
    })
    try:
        actuel = meteo["current"]
        return {
            "ville": lieu["name"],
            "pays": lieu.get("country", "?"),
            "temperature": actuel["temperature_2m"],
            "humidite": actuel["relative_humidity_2m"],
            "vent": actuel["wind_speed_10m"],
            "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        }
    except KeyError as e:
        raise ErreurAPI(f"Champ manquant dans la réponse : {e}") from e
