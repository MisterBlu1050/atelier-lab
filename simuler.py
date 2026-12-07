"""Calcule un scénario fictif sans jamais créditer les ventes espérées."""
import argparse
import json
from pathlib import Path


def montant(value):
    if type(value) is not int or value < 0:
        raise ValueError("Un montant doit être un entier positif ou nul en centimes.")
    return value


def simuler(atelier, scenario):
    initial = montant(atelier["caisse_initiale_centimes"])
    solde, prevu = initial, 0
    for ligne in scenario["lignes"]:
        somme = montant(ligne["centimes"])
        nature = ligne["type"]
        if nature == "cout":
            solde -= somme
            if solde < 0:
                raise ValueError(f'Caisse fictive dépassée à l’étape : {ligne["libelle"]}')
        elif nature == "vente_esperee":
            prevu += somme
        else:
            raise ValueError(f"Type non reconnu : {nature}")
    return {"initial": initial, "couts": initial - solde,
            "ventes_esperees_non_creditees": prevu, "reste_sans_vente": solde}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("atelier", type=Path)
    parser.add_argument("scenario", type=Path)
    args = parser.parse_args()
    try:
        atelier = json.loads(args.atelier.read_text(encoding="utf-8-sig"))
        scenario = json.loads(args.scenario.read_text(encoding="utf-8-sig"))
        result = simuler(atelier, scenario)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f"Scénario refusé : {error}\n")
    for cle, valeur in result.items():
        print(f"{cle.replace('_', ' ').capitalize()} : {valeur // 100},{valeur % 100:02d} {atelier.get('devise', 'EUR')}")


if __name__ == "__main__":
    main()
