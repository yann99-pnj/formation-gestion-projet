"""Quatre personnes seulement : le planning tient-il encore ?"""
from robot import TACHES, DUREES, ordre, avant, calcule
tot, tard, fin = calcule(DUREES)
charge = [sum(TACHES[t][3] for t in TACHES if tot[t] <= j < tot[t]+DUREES[t]) for j in range(fin)]
print("Personnes occupées chaque jour, au plus tôt :")
print("  " + "".join(str(c) for c in charge), f"  pic : {max(charge)}")

def nivelle(maxi, cle):
    """Chaque jour, lance les tâches prêtes, les plus urgentes d'abord, tant qu'il reste du monde."""
    debut, j = {}, 0
    while len(debut) < len(TACHES):
        libre = maxi - sum(TACHES[t][3] for t, d in debut.items() if d <= j < d+DUREES[t])
        pretes = [t for t in TACHES if t not in debut and
                  all(p in debut and debut[p]+DUREES[p] <= j for p in avant(t))]
        for t in sorted(pretes, key=cle):
            if TACHES[t][3] <= libre:
                debut[t] = j; libre -= TACHES[t][3]
        j += 1
    return debut, max(debut[t]+DUREES[t] for t in debut)

print("\n équipe   urgentes d'abord   courtes d'abord")
for n in (7, 6, 5, 4):
    print(f"  {n} pers. {nivelle(n, lambda t: tard[t])[1]:9d} jours {nivelle(n, lambda t: DUREES[t])[1]:12d} jours")
d, f = nivelle(4, lambda t: tard[t])
print("\nPlanning à 4 personnes :", ", ".join(f"{t} j{d[t]}" for t in sorted(d, key=d.get)))
