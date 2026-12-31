"""Gagner des jours en payant : où dépenser ? Un programme linéaire répond."""
import numpy as np
from scipy.optimize import linprog
from robot import TACHES, DUREES, avant, calcule
# jours qu'on peut gagner, prix par jour gagné (DH)
GAIN = {"A": (1,400), "B": (1,300), "C": (8,350), "D": (2,250), "E": (2,300), "F": (3,500),
        "G": (5,450), "H": (1,600), "I": (2,700), "J": (3,650), "K": (1,200)}
T = list(TACHES); n = len(T); i = {t: k for k, t in enumerate(T)}
def accelere(delai):
    # variables : début de chaque tâche, puis jours gagnés
    c = [0]*n + [GAIN[t][1] for t in T]; A, b = [], []
    for t in T:
        for p in avant(t):                                   # début(t) >= début(p) + durée(p) - gain(p)
            l = [0]*2*n; l[i[p]] = 1; l[n+i[p]] = -1; l[i[t]] = -1; A.append(l); b.append(-DUREES[p])
        l = [0]*2*n; l[i[t]] = 1; l[n+i[t]] = -1; A.append(l); b.append(delai-DUREES[t])
    r = linprog(c, A, b, bounds=[(0, None)]*n + [(0, GAIN[t][0]) for t in T], method="highs")
    return r if r.success else None
fin = calcule(DUREES)[2]; prec = 0
print("délai   surcoût   ce jour coûte   tâches accélérées")
for d in range(fin, 0, -1):
    r = accelere(d)
    if r is None:
        print(f"{d:4d}   impossible, à n'importe quel prix"); break
    g = {t: round(r.x[n+i[t]]) for t in T if r.x[n+i[t]] > .01}
    print(f"{d:4d} {r.fun:9.0f} {r.fun-prec:12.0f}      {', '.join(f'{t}-{x}' for t, x in g.items())}"); prec = r.fun
d = dict(DUREES); d["G"] -= 5
print(f"\nPayer 2250 DH pour gagner 5 jours sur G, seule : fin au jour {calcule(d)[2]}. Rien gagné.")
