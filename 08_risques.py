"""Le registre des risques, en dirhams : combien mettre de côté ?"""
import numpy as np
# probabilité, coût si ça arrive (mini, maxi), parade : coût, nouvelle probabilité
R = {"Moteur grillé aux essais":        (.30, (1200, 2600), ("moteur de rechange", 900, .30, .10)),
     "Composant livré en retard":       (.35, (1500, 6000), ("second fournisseur", 600, .10, 1)),
     "Carte à refaire":                 (.40, (1500, 3000), ("relecture par un pair", 200, .20, 1)),
     "Un membre quitte l'équipe":       (.10, (3000, 9000), ("travail en binôme", 800, .10, .40)),
     "Batterie abîmée":                 (.15, (900, 1800),  ("chargeur adapté", 350, .03, 1)),
     "Salle d'essais indisponible":     (.20, (500, 1500),  ("réservation tôt", 0, .05, 1))}
print("risque                       proba  coût moyen  attendu   parade                 après  utile ?")
garde = []
for nom, (p, (a, b), (par, prix, p2, k)) in R.items():
    e, e2 = p*(a+b)/2, p2*k*(a+b)/2; ok = e-e2 > prix; garde.append(ok)
    print(f"{nom:28s} {p:4.0%} {(a+b)/2:9.0f} {e:9.0f}   {par:22s}{e2:5.0f}  {'oui' if ok else 'non'} ({e-e2-prix:+.0f})")
r = np.random.default_rng(3); N = 50000
def simule(parades):
    c = np.zeros(N)
    for (p, (a, b), (_, prix, p2, k)), g in zip(R.values(), parades):
        if g: p = p2; a *= k; b *= k; c += prix
        c += (r.random(N) < p)*r.uniform(a, b, N)
    return c
for nom, c in (("sans parade", simule([False]*6)), ("avec les parades utiles", simule(garde))):
    print(f"\n{nom} : en moyenne {c.mean():.0f} DH, rien du tout {100*(c < 1).mean():.0f} fois sur 100")
    print(f"  réserve à prévoir pour tenir 80 fois sur 100 : {np.percentile(c, 80):.0f} DH ; 95 fois : {np.percentile(c, 95):.0f} DH")
