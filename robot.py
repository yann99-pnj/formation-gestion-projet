"""Le projet qui sert dans toute la formation : un robot mobile livreur, en une année d'étude.
Chaque tâche : nom, durée prévue (jours), tâches à finir avant, personnes occupées, coût (DH)."""
TACHES = {
    "A": ("Cahier des charges",      5, "",    2,  1500),
    "B": ("Choix des composants",    4, "A",   1,   800),
    "C": ("Commande et livraison",  15, "B",   0, 14000),
    "D": ("Dessin du châssis",       8, "A",   2,  2400),
    "E": ("Impression, découpe",     6, "D",   1,  3200),
    "F": ("Carte électronique",     10, "B",   2,  4500),
    "G": ("Logiciel en simulation", 18, "A",   2,  5400),
    "H": ("Montage",                 4, "C E F", 3, 1200),
    "I": ("Intégration",             8, "G H", 3,  2400),
    "J": ("Essais et corrections",  10, "I",   3,  3000),
    "K": ("Dossier et soutenance",   5, "J",   4,  1600),
}

def avant(t):
    return TACHES[t][2].split()

def ordre(taches=TACHES):
    """Range les tâches : chacune après celles dont elle dépend."""
    fait = []
    while len(fait) < len(taches):
        libres = [t for t in taches if t not in fait and all(p in fait for p in avant(t))]
        if not libres:
            raise ValueError("boucle : des tâches s'attendent l'une l'autre")
        fait += libres
    return fait

def calcule(duree):
    """Chemin critique : dates au plus tôt, au plus tard, marges."""
    o = ordre(); tot = {}; tard = {}
    for t in o:                                   # aller : au plus tôt
        tot[t] = max((tot[p] + duree[p] for p in avant(t)), default=0)
    fin = max(tot[t] + duree[t] for t in o)
    for t in reversed(o):                         # retour : au plus tard
        suivantes = [s for s in o if t in avant(s)]
        tard[t] = min((tard[s] for s in suivantes), default=fin) - duree[t]
    return tot, tard, fin

DUREES = {t: v[1] for t, v in TACHES.items()}
