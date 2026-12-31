"""Pourquoi limiter le travail en cours ? Une équipe de trois, simulée."""
import numpy as np
def equipe(limite, jours=3000, graine=0, perte=.12):
    """Trois personnes se partagent les cartes ouvertes. Chaque carte en plus par personne coûte
    un peu d'attention (perte). Une carte demande 1 à 5 jours de travail."""
    r = np.random.default_rng(graine); cours, delais, finies = [], [], 0
    for j in range(jours):
        while len(cours) < limite: cours.append([r.uniform(1, 5), j])
        actifs = min(3, len(cours)); par = len(cours)/3
        effort = actifs/(1+perte*max(0, par-1))/len(cours)
        for c in cours: c[0] -= effort
        for c in [c for c in cours if c[0] <= 0]: delais.append(j-c[1]+1); cours.remove(c)
    return len(delais)/jours, np.mean(delais[50:]), np.percentile(delais[50:], 85)
print("cartes ouvertes   finies par semaine   délai moyen   85 % finies en   Little : en cours / débit")
for w in (2, 3, 4, 6, 9, 15, 24):
    d, m, q = equipe(w)
    print(f"{w:9d} {5*d:20.1f} {m:15.1f} j {q:12.0f} j {w/d:16.1f} j")
