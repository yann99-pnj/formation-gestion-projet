"""Ce projet rapporte-t-il ? Valeur actuelle nette, taux interne, délai de retour."""
from scipy.optimize import brentq
def van(flux, i): return sum(f/(1+i)**k for k, f in enumerate(flux))
def retour(flux, i=0):
    s = 0
    for k, f in enumerate(flux):
        a = f/(1+i)**k
        if s < 0 <= s+a: return k-1 + -s/a
        s += a
P = {"Robot palettiseur": [-600000, 180000, 190000, 190000, 180000, 170000],
     "Convoyeur simple":  [-200000,  75000,  75000,  70000,  60000,  50000],
     "Ligne complète":    [-1500000, 250000, 400000, 450000, 500000, 550000]}
print("projet               VAN à 8 %   VAN à 15 %     TRI    retour simple   retour actualisé")
for n, f in P.items():
    ra = retour(f, .08)
    print(f"{n:20s} {van(f, .08):10.0f} {van(f, .15):11.0f} {100*brentq(lambda i: van(f, i), 0, 1):8.1f} % {retour(f):9.1f} ans {ra:13.1f} ans")
f = P["Robot palettiseur"]
print("\nPalettiseur, si les gains sont plus faibles que prévu (à 8 %) :")
for b in (.05, .1, .2, .3): print(f"  gains -{100*b:2.0f} % : VAN = {van([f[0]]+[x*(1-b) for x in f[1:]], .08):8.0f} DH")
s = brentq(lambda b: van([f[0]]+[x*(1-b) for x in f[1:]], .08), 0, 1)
print(f"  seuil : le projet perd de l'argent si les gains baissent de plus de {100*s:.0f} %")
