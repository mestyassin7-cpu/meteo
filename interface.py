"""Bonus : interface graphique Tkinter."""
import tkinter as tk
from tkinter import messagebox, ttk

import api
import services
import stockage

COLONNES = ("ville", "pays", "temperature", "humidite", "vent", "date")
TITRES = ("Ville", "Pays", "°C", "Humidité %", "Vent km/h", "Date")


def main():
    fenetre = tk.Tk()
    fenetre.title("Météo des villes")
    collection, avertissement = stockage.charger()

    saisie = tk.StringVar()
    barre = ttk.Frame(fenetre, padding=8)
    barre.pack(fill="x")
    ttk.Entry(barre, textvariable=saisie).pack(side="left", fill="x", expand=True)

    tableau = ttk.Treeview(fenetre, columns=COLONNES, show="headings")
    for colonne, titre in zip(COLONNES, TITRES):
        tableau.heading(colonne, text=titre)
        tableau.column(colonne, width=110)
    tableau.pack(fill="both", expand=True, padx=8, pady=8)

    def montrer(liste):
        tableau.delete(*tableau.get_children())
        for f in liste:
            tableau.insert("", "end", values=[f[c] for c in COLONNES])

    def ajouter():
        nom = saisie.get().strip()
        if len(nom) < 2:
            messagebox.showwarning("Saisie", "Tapez au moins 2 caractères.")
            return
        try:
            fiche = api.chercher_meteo(nom)
        except api.ErreurAPI as e:
            messagebox.showerror("Erreur", str(e))
            return
        if fiche is None:
            messagebox.showinfo("Résultat", "Ville introuvable.")
            return
        services.ajouter(collection, fiche)
        if not stockage.enregistrer(collection):
            messagebox.showerror("Erreur", "Impossible d'enregistrer.")
        montrer(collection)

    for texte, action in (
            ("Ajouter", ajouter),
            ("Rechercher", lambda: montrer(services.rechercher(collection, saisie.get()))),
            ("Tout afficher", lambda: montrer(collection))):
        ttk.Button(barre, text=texte, command=action).pack(side="left", padx=3)

    montrer(collection)
    if avertissement:
        messagebox.showwarning("Fichier", avertissement)
    fenetre.mainloop()


if __name__ == "__main__":
    main()
