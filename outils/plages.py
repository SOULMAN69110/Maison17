"""Retient les derniers jours de chaque plage du chauffage, pour pouvoir la désactiver puis la réactiver.

Le radiateur n'a pas d'interrupteur par plage : une plage désactivée est une plage sans aucun jour (il garde ses
heures). Cette mémoire est dans le coffre chiffré (historique/plages-jours.json), donc commune à tous les appareils.
Chaque plage sans jour reçoit « jours_avant » dans chauffage.json ; la page Chauffage les remet à la réactivation.
Une plage sans jour réglée sur 00:00-00:10 a été vidée depuis la page : on oublie ses jours.

Usage : python3 outils/plages.py site/chauffage.json
"""
import json
import os
import sys

MEMOIRE = os.path.join("historique", "plages-jours.json")
VIDE = ("00:00", "00:10")   # même marque dans chauffage.html


def completer(pieces, memoire):
    for p in pieces:
        for x in p.get("plages", []):
            if not 1 <= x["plage"] <= 6:
                continue
            cle = str(p["numero"]) + "-" + str(x["plage"])
            if x["jours"]:
                memoire[cle] = x["jours"]
            elif (x["debut"], x["fin"]) == VIDE:
                memoire.pop(cle, None)
            elif cle in memoire:
                x["jours_avant"] = memoire[cle]


def main(chemin):
    with open(chemin, encoding="utf-8") as f:
        chauffage = json.load(f)
    if not chauffage.get("disponible"):
        print("Plages : chauffage indisponible, mémoire inchangée")
        return
    memoire = {}
    if os.path.exists(MEMOIRE):
        with open(MEMOIRE, encoding="utf-8") as f:
            memoire = json.load(f)
    completer(chauffage.get("pieces", []), memoire)
    os.makedirs(os.path.dirname(MEMOIRE), exist_ok=True)
    with open(MEMOIRE, "w", encoding="utf-8") as f:
        json.dump(memoire, f, sort_keys=True)
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(chauffage, f, ensure_ascii=False, indent=1)
    print("Plages : mémoire à jour")


if __name__ == "__main__":
    main(sys.argv[1])
