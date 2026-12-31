"""Le diagramme de Gantt, au jour près."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from robot import TACHES, DUREES, ordre, calcule
tot, tard, fin = calcule(DUREES)
o = ordre()
for t in o:
    m = tard[t] - tot[t]; c = "█" if m == 0 else "▒"
    print(f"{t} |{' '*tot[t]}{c*DUREES[t]}{'·'*m}")
print("  |" + "".join(f"{j:<10d}" for j in range(0, fin, 10)))
print("█ critique   ▒ avec marge   · marge libre")
fig, ax = plt.subplots(figsize=(9, 4.6))
for i, t in enumerate(o):
    m = tard[t] - tot[t]
    ax.barh(i, DUREES[t], left=tot[t], color="#c2410c" if m == 0 else "#7aa7c7", height=.6)
    if m: ax.barh(i, m, left=tot[t]+DUREES[t], color="none", edgecolor="#7aa7c7", hatch="///", height=.6, lw=.8)
ax.set_yticks(range(len(o)), [f"{t}  {TACHES[t][0]}" for t in o]); ax.invert_yaxis()
ax.set_xlabel("jours ouvrés"); ax.grid(axis="x", alpha=.3); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
plt.tight_layout(); plt.savefig("gantt.webp", dpi=110)
