"""Découper un projet : l'arbre des livrables, et le budget qui remonte."""
ARBRE = {"Robot livreur": {
    "Mécanique":    {"Châssis dessiné": 2400, "Pièces fabriquées": 3200},
    "Électronique": {"Composants achetés": 14800, "Carte de puissance": 4500},
    "Logiciel":     {"Simulation": 5400, "Intégration sur robot": 2400},
    "Validation":   {"Montage": 1200, "Essais": 3000},
    "Pilotage":     {"Cahier des charges": 1500, "Dossier, soutenance": 1600}}}

def total(n):
    return n if isinstance(n, int) else sum(total(x) for x in n.values())

def montre(nom, n, code="", niveau=0):
    print(f"{'  '*niveau}{code:4s}{nom:{34-2*niveau}s}{total(n):8d} DH")
    if isinstance(n, dict):
        for i, (k, x) in enumerate(n.items(), 1):
            montre(k, x, f"{code}.{i}" if code else str(i), niveau+1)

for nom, n in ARBRE.items():
    montre(nom, n)
feuilles = [x for lot in ARBRE["Robot livreur"].values() for x in lot.values()]
print(f"\n{len(feuilles)} lots de travail. Le plus gros pèse {100*max(feuilles)/sum(feuilles):.0f} % du budget.")
