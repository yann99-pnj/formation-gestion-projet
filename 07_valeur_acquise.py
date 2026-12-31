"""La valeur acquise : en avance ? dans le budget ? Et à la fin ?"""
from robot import TACHES, DUREES, calcule
tot, tard, fin = calcule(DUREES); BAC = sum(v[4] for v in TACHES.values())
JOUR = 25
# relevé du jour 25 : part vraiment finie, et argent vraiment dépensé
FAIT = {"A": (1, 1700), "B": (1, 800), "C": (1, 15800), "D": (1, 3100), "E": (.5, 2100), "F": (.6, 3600), "G": (.55, 3900)}
prevu = sum(v[4]*min(1, max(0, (JOUR-tot[t])/DUREES[t])) for t, v in TACHES.items())
acquis = sum(TACHES[t][4]*p for t, (p, _) in FAIT.items())
reel = sum(d for _, d in FAIT.values())
cpi, spi = acquis/reel, acquis/prevu
print(f"Budget total (BAC)              {BAC:7.0f} DH")
print(f"Jour {JOUR} : valeur prévue (PV)    {prevu:7.0f}")
print(f"          valeur acquise (EV)   {acquis:7.0f}")
print(f"          coût réel (AC)        {reel:7.0f}\n")
print(f"Écart de coût  EV - AC = {acquis-reel:6.0f} DH    indice CPI = {cpi:.2f}")
print(f"Écart de délai EV - PV = {acquis-prevu:6.0f} DH    indice SPI = {spi:.2f}\n")
print(f"À la fin, si le reste coûte comme prévu       : {reel+BAC-acquis:6.0f} DH")
print(f"À la fin, si la dérive continue (BAC/CPI)      : {BAC/cpi:6.0f} DH")
print(f"À la fin, si coût et délai pèsent (CPI x SPI)  : {reel+(BAC-acquis)/(cpi*spi):6.0f} DH")
print(f"Efficacité à tenir pour finir au budget (TCPI) : {(BAC-acquis)/(BAC-reel):.2f}")
sans_c = {t: v for t, v in FAIT.items() if t != "C"}
ev = sum(TACHES[t][4]*p for t, (p, _) in sans_c.items()); ac = sum(d for _, d in sans_c.values())
pv = prevu - TACHES["C"][4]
print(f"\nSans la grosse commande de composants : CPI = {ev/ac:.2f}, SPI = {ev/pv:.2f}")
