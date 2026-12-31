"""Projet 3 : le client veut le robot dix jours plus tôt. Quatre réponses, comparées sur vingt mille futurs."""
import numpy as np
from robot import TACHES, ordre, avant
E3 = {"A": (3,5,9), "B": (2,4,8), "C": (10,15,35), "D": (6,8,14), "E": (4,6,12), "F": (7,10,20),
      "G": (13,18,32), "H": (3,4,8), "I": (5,8,18), "J": (6,10,22), "K": (4,5,7)}
LIMITE, PENALITE = 52, 500                  # jour promis, DH par jour de retard
BASE = sum(v[4] for v in TACHES.values())
OPTIONS = {
 "Ne rien changer":           ({}, 0, 1.0),
 "Livraison express":         ({"C": (4, 6, 12)}, 2800, 1.0),
 "Express + 1 développeur":   ({"C": (4, 6, 12), "G": (11, 15, 26), "I": (4, 7, 15)}, 2800+3600, 1.0),
 "Express + périmètre réduit":({"C": (4, 6, 12), "G": (10, 13, 22), "I": (4, 6, 12), "J": (5, 7, 14)}, 2800-900, .8)}
def simule(ch, N=20000):
    r = np.random.default_rng(5); fin = {}
    for t in ordre():
        a, m, b = ch.get(t, E3[t]); d = a+(b-a)*r.beta(1+4*(m-a)/(b-a), 1+4*(b-m)/(b-a), N)
        fin[t] = d + (np.max([fin[p] for p in avant(t)], axis=0) if avant(t) else 0)
    return fin["K"]
print(f"Promis : jour {LIMITE}. Retard : {PENALITE} DH par jour.\n")
print("option                        moitié  8 sur 10   tenu   coût + pénalités   fonctions livrées")
for nom, (ch, prix, part) in OPTIONS.items():
    T = simule(ch); pen = PENALITE*np.maximum(0, T-LIMITE).mean()
    print(f"{nom:28s} j{np.percentile(T, 50):4.0f}    j{np.percentile(T, 80):4.0f} {100*(T <= LIMITE).mean():6.0f} % {BASE+prix+pen:12.0f} DH {100*part:14.0f} %")
