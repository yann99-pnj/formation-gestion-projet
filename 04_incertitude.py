"""Trois estimations par tâche, puis vingt mille projets simulés."""
import numpy as np
from robot import TACHES, DUREES, ordre, avant, calcule
# optimiste, probable, pessimiste
E3 = {"A": (3,5,9), "B": (2,4,8), "C": (10,15,35), "D": (6,8,14), "E": (4,6,12), "F": (7,10,20),
      "G": (13,18,32), "H": (3,4,8), "I": (5,8,18), "J": (6,10,22), "K": (4,5,7)}
print("Fin si tout se passe comme prévu :", calcule(DUREES)[2], "jours\n")
crit = [t for t in ordre() if calcule(DUREES)[0][t] == calcule(DUREES)[1][t]]
moy = sum((a+4*m+b)/6 for a, m, b in (E3[t] for t in crit))
ect = sum(((b-a)/6)**2 for a, m, b in (E3[t] for t in crit))**.5
print(f"Méthode PERT, sur le chemin critique : {moy:.1f} jours, écart-type {ect:.1f}")
r = np.random.default_rng(1); N = 20000
tir = {t: a + (b-a)*r.beta(1+4*(m-a)/(b-a), 1+4*(b-m)/(b-a), N) for t, (a, m, b) in E3.items()}
fin = {}
for t in ordre():
    debut = np.max([fin[p] for p in avant(t)], axis=0) if avant(t) else np.zeros(N)
    fin[t] = debut + tir[t]
T = fin["K"]
print(f"Simulation : moyenne {T.mean():.1f} jours, écart-type {T.std():.1f}")
print(f"Chance de finir en {calcule(DUREES)[2]} jours : {100*(T <= calcule(DUREES)[2]).mean():.0f} %")
for p in (50, 80, 95):
    print(f"  date tenue {p} fois sur 100 : jour {np.percentile(T, p):.0f}")
branche = np.argmax([fin["C"], fin["E"], fin["F"]], axis=0)
attend = np.where(fin["G"] > fin["H"], 1, 0)
print(f"\nLe logiciel (G) devient critique dans {100*attend.mean():.0f} % des projets simulés")
print("Tâches qui font le plus varier la date de fin :")
for t, c in sorted(((t, np.corrcoef(tir[t], T)[0, 1]) for t in E3), key=lambda x: -x[1])[:4]:
    print(f"  {t} {TACHES[t][0]:24s} corrélation {c:.2f}")
