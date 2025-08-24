"""
Projet : Histogramme des Notes (0–20)
Auteur : Alexandre
Description : Simuler 100 notes sur 20 et tracer leur distribution.
"""

import numpy as np
import matplotlib.pyplot as plt

# 1. Génération des notes (loi normale centrée sur 12, écart-type 3)
rng = np.random.default_rng(seed=42)  # graine aléatoire pour reproductibilité
notes = rng.normal(loc=12, scale=3, size=100)

# On tronque les notes dans l'intervalle [0, 20]
notes = np.clip(notes, 0, 20)

# 2. Quelques statistiques descriptives
print("📊 Statistiques sur les notes simulées")
print(f"Nombre de notes : {len(notes)}")
print(f"Minimum : {notes.min():.2f}")
print(f"Maximum : {notes.max():.2f}")
print(f"Moyenne : {notes.mean():.2f}")
print(f"Écart-type : {notes.std():.2f}")

# 3. Tracer l'histogramme
plt.figure(figsize=(7, 5))
plt.hist(notes, bins=21, edgecolor="black")
plt.title("Distribution des 100 notes (0–20)")
plt.xlabel("Note")
plt.ylabel("Fréquence")
plt.grid(axis="y", linestyle="--", alpha=0.7)
plt.show()
