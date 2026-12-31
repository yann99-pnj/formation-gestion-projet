"""Le chemin critique : quelles tâches n'ont pas le droit de glisser ?"""
from robot import TACHES, DUREES, ordre, calcule
tot, tard, fin = calcule(DUREES)
print("     tâche                    durée  au plus tôt  au plus tard  marge")
for t in ordre():
    m = tard[t] - tot[t]
    print(f"  {t}  {TACHES[t][0]:24s} {DUREES[t]:4d} {tot[t]:10d} {tard[t]:13d} {m:8d}{'  <- critique' if m == 0 else ''}")
print("\nFin du projet : jour", fin)
print("Chemin critique :", " > ".join(t for t in ordre() if tard[t] == tot[t]))
print("Somme de toutes les durées :", sum(DUREES.values()), "jours")
for t, n in (("G", 5), ("G", 12), ("C", 5)):
    d = dict(DUREES); d[t] += n
    print(f"{t} prend {n:2d} jours de retard -> le projet finit au jour {calcule(d)[2]} (+{calcule(d)[2]-fin})")
