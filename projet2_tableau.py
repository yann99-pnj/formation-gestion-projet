"""Projet 2 : le tableau de bord. Un relevé par semaine, une page à lire en une minute."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
from robot import TACHES, DUREES, calcule
tot, _, fin = calcule(DUREES); BAC = sum(v[4] for v in TACHES.values())
pv = lambda j: sum(v[4]*min(1, max(0, (j-tot[t])/DUREES[t])) for t, v in TACHES.items())
J  = [5, 10, 15, 20, 25, 30, 35]
EV = [1350, 6100, 14200, 21000, 25970, 30900, 33300]          # valeur acquise relevée
AC = [1700, 7100, 16500, 24500, 31000, 36000, 39900]          # dépensé
print("jour   prévu   acquis   dépensé    CPI    SPI   coût final estimé")
for j, e, a in zip(J, EV, AC):
    print(f"{j:4d} {pv(j):7.0f} {e:8d} {a:9d} {e/a:7.2f} {e/pv(j):6.2f} {BAC*a/e:12.0f}")
# délai « acquis » : à quel jour du plan correspond la valeur acquise ?
g = np.linspace(0, fin, 2000); es = g[np.argmax([pv(x) >= EV[-1] for x in g])]
print(f"\nLe travail fait au jour {J[-1]} aurait dû l'être au jour {es:.0f} : {J[-1]-es:.0f} jours de retard")
print(f"Fin estimée : jour {fin*J[-1]/es:.0f} au lieu de {fin}")
fig, ax = plt.subplots(1, 2, figsize=(10, 4.2), width_ratios=[1.7, 1])
ax[0].plot(g, [pv(x)/1000 for x in g], color="#8a8178", lw=2); ax[0].plot([0]+J, [0]+[x/1000 for x in EV], "o-", color="#1d6f8c", lw=2.5)
ax[0].plot([0]+J, [0]+[x/1000 for x in AC], "s-", color="#c2410c", lw=2.5)
ax[0].text(43, 35, "prévu", color="#6b635b"); ax[0].text(36, 32, "acquis", color="#1d6f8c"); ax[0].text(36, 40.6, "dépensé", color="#c2410c")
ax[0].set_xlabel("jour"); ax[0].set_ylabel("milliers de DH"); ax[0].set_title("On dépense plus qu'on n'avance", loc="left", fontsize=12)
ax[1].axhline(1, color="#8a8178", lw=1); ax[1].plot(J, [e/a for e, a in zip(EV, AC)], "o-", color="#c2410c"); ax[1].plot(J, [e/pv(j) for e, j in zip(EV, J)], "o-", color="#1d6f8c")
ax[1].text(6,.77, "coût (CPI)", color="#c2410c"); ax[1].text(18, .965, "délai (SPI)", color="#1d6f8c"); ax[1].set_ylim(.7, 1.1); ax[1].set_xlabel("jour"); ax[1].set_title("Sous 1 : alerte", loc="left", fontsize=12)
for a in ax:
    a.grid(alpha=.25)
    for s in ("top", "right"): a.spines[s].set_visible(False)
plt.tight_layout(); plt.savefig("tableau.webp", dpi=110)
