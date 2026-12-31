"""Quand aurons-nous fini ? On rejoue les sprints passés, dix mille fois."""
import numpy as np
VITESSES = [18, 24, 15, 21, 26, 19]           # points finis à chaque sprint
RESTE = 130
print("Vitesse moyenne :", round(np.mean(VITESSES), 1), "points par sprint")
print(f"Réponse naïve   : {RESTE/np.mean(VITESSES):.1f} sprints, donc {int(np.ceil(RESTE/np.mean(VITESSES)))}\n")
r = np.random.default_rng(0)
def prevoir(reste, ajout=0, N=10000):
    n = np.zeros(N, int)
    for k in range(N):
        x = reste
        while x > 0:
            x += -r.choice(VITESSES) + (r.poisson(ajout) if ajout else 0); n[k] += 1
    return n
for nom, a in (("périmètre figé", 0), ("4 points ajoutés par sprint", 4), ("10 points ajoutés par sprint", 10)):
    n = prevoir(RESTE, a)
    print(f"{nom:30s} " + "  ".join(f"{100*(n <= k).mean():3.0f} % en {k}" for k in (6, 7, 8, 10, 13)))
    print(f"{'':30s} 85 fois sur 100 : {int(np.percentile(n, 85))} sprints")
