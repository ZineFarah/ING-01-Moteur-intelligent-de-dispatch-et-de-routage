import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


ambulances = {
    "A1": (3, 4), "A2": (15, 3), "A3": (10, 10), "A4": (4, 16), "A5": (17, 15),
}
# 1 = vital, 2 = urgent, 3 = non critique
appels = {
    "C1": (2, 6, 1),  "C2": (14, 5, 2),  "C3": (9, 12, 1),  "C4": (5, 18, 3),
    "C5": (18, 13, 2), "C6": (11, 8, 3),  "C7": (7, 3, 2),   "C8": (16, 17, 1),
    "C9": (12, 15, 3), "C10": (3, 12, 2),
}
VITESSE_KMH = 40       
DUREE_INTERVENTION = 25 

def dist(a, b):
    return float(np.hypot(a[0] - b[0], a[1] - b[1]))

# priorité d'abord, puis ambulance qui arrive le plus tôt
etat = {k: {"pos": v, "libre_a": 0.0, "missions": []} for k, v in ambulances.items()}

ordre = sorted(appels.items(), key=lambda kv: kv[1][2])  
affectations = {}
for nom, (x, y, prio) in ordre:
    meilleur, t_min = None, float("inf")
    for amb, e in etat.items():
        trajet = dist(e["pos"], (x, y)) / VITESSE_KMH * 60          
        arrivee = e["libre_a"] + trajet                              
        if arrivee < t_min:
            meilleur, t_min = amb, arrivee
    e = etat[meilleur]
    e["missions"].append(nom)
    e["pos"] = (x, y)
    e["libre_a"] = t_min + DUREE_INTERVENTION
    affectations[nom] = (meilleur, round(t_min, 1), prio)

print(f"{'Appel':<6}{'Prio':<6}{'Ambulance':<11}{'Arrivée (min)'}")
for nom in appels:
    amb, t, prio = affectations[nom]
    print(f"{nom:<6}{prio:<6}{amb:<11}{t}")
print("\nMissions par ambulance :", {k: v["missions"] for k, v in etat.items()})
print("Temps moyen d'arrivée, priorité 1 :",
      round(np.mean([t for _, t, p in affectations.values() if p == 1]), 1), "min")

#  Carte 
couleurs = dict(zip(ambulances, ["tab:blue", "tab:orange", "tab:green", "tab:purple", "tab:brown"]))
fig, ax = plt.subplots(figsize=(8, 8))
for nom, (x, y, prio) in appels.items():
    amb = affectations[nom][0]
    ax.plot(*zip(ambulances[amb], (x, y)), "--", color=couleurs[amb], alpha=.5)
    ax.scatter(x, y, marker="o", s=160 - 40 * prio, color=couleurs[amb], edgecolor="red" if prio == 1 else "k", linewidth=2)
    ax.annotate(f"{nom} (P{prio})", (x, y), textcoords="offset points", xytext=(6, 6), fontsize=8)
for amb, (x, y) in ambulances.items():
    ax.scatter(x, y, marker="s", s=200, color=couleurs[amb])
    ax.annotate(amb, (x, y), textcoords="offset points", xytext=(-4, -14), fontsize=9, fontweight="bold")
ax.set_xlim(0, 20); ax.set_ylim(0, 20); ax.grid(alpha=.3); ax.set_aspect("equal")
ax.set_title("Affectation des appels aux ambulances\n(carré = ambulance, rond = appel, contour rouge = priorité 1)")
plt.savefig("carte_affectation.png", dpi=150, bbox_inches="tight")
