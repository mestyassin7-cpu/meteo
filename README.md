# Météo des villes (DS2 ECUEF132)

Produit de données : interroge l'API Open-Meteo (gratuite, sans clé),
enregistre les villes dans un fichier JSON et permet de les exploiter.

## Lancement
Python 3.8+, aucune bibliothèque à installer.

    python main.py        # menu console
    python interface.py   # interface graphique (bonus)

## Organisation
| Fichier | Rôle |
|---|---|
| api.py | accès à l'API |
| stockage.py | lecture / écriture JSON |
| services.py | ajout, recherche, statistiques, export CSV |
| main.py | menu console |
| interface.py | interface Tkinter |

## Erreurs gérées
Pas de réseau, erreur serveur, ville introuvable, saisie invalide,
fichier abîmé (copie .bak), échec d'écriture.

## Équipe
- À compléter
