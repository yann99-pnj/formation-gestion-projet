"""Projet 1 : du tableau de tâches au plan complet. Remplace TON_PROJET par le tien."""
import numpy as np
# nom : (optimiste, probable, pessimiste, dépend de, coût)
TON_PROJET = {
 "Lire la littérature":   (4, 6, 12, [], 0),
 "Maquette papier":       (1, 2, 4,  ["Lire la littérature"], 100),
 "Acheter les capteurs":  (5, 9, 25, ["Maquette papier"], 1800),
 "Pilotes des capteurs":  (3, 5, 12, ["Acheter les capteurs"], 0),
 "Interface":             (5, 8, 15, ["Maquette papier"], 0),
 "Boîtier imprimé":       (2, 4, 9,  ["Maquette papier"], 250),
 "Assemblage":            (1, 2, 5,  ["Pilotes des capteurs", "Boîtier imprimé", "Interface"], 100),
 "Essais utilisateurs":   (3, 5, 10, ["Assemblage"], 200),
 "Rapport":               (3, 4, 7,  ["Essais utilisateurs"], 50)}
ECHEANCE = 45

def ordre(P):
    f = []
    while len(f) < len(P):
        l = [t for t in P if t not in f and all(d in f for d in P[t][3])]
        assert l, "Dépendances en boucle, ou nom mal écrit"
        f += l
    return f
def simule(P, N=20000, graine=0):
    r = np.random.default_rng(graine); fin = {}; duree = {}
    for t in ordre(P):
        a, m, b, dep, _ = P[t]
        duree[t] = a+(b-a)*r.beta(1+4*(m-a)/(b-a), 1+4*(b-m)/(b-a), N)
        fin[t] = duree[t] + (np.max([fin[d] for d in dep], axis=0) if dep else 0)
    T = np.max(list(fin.values()), axis=0); tard = {}
    for t in reversed(ordre(P)):
        s = [tard[x]-duree[x] for x in P if t in P[x][3]]
        tard[t] = np.min(s, axis=0) if s else T
    return T, {t: float(np.mean(tard[t]-fin[t] < 1e-6)) for t in P}, duree

T, crit, D = simule(TON_PROJET)
print(f"{len(TON_PROJET)} tâches, {sum(p[4] for p in TON_PROJET.values())} DH d'achats")
print("Date tenue 50 / 80 / 95 fois sur 100 : jours", " / ".join(f"{np.percentile(T, p):.0f}" for p in (50, 80, 95)))
print(f"Chance de tenir l'échéance du jour {ECHEANCE} : {100*(T <= ECHEANCE).mean():.0f} %\n")
print("tâche                  critique dans   si elle échappe au pire, on gagne")
for t in sorted(crit, key=crit.get, reverse=True):
    Q = dict(TON_PROJET); a, m, b, d, c = Q[t]; Q[t] = (a, m, m+(b-m)*.25, d, c)
    print(f"  {t:22s} {100*crit[t]:4.0f} %      {max(0, np.percentile(T, 80)-np.percentile(simule(Q)[0], 80)):5.1f} jours sur la date à 80 %")
