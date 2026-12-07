import unittest
from simuler import simuler


class TestCaisse(unittest.TestCase):
    def calculer(self, *lignes):
        return simuler({"caisse_initiale_centimes": 20000}, {"lignes": [
            {"libelle": "test", "type": t, "centimes": n} for t, n in lignes]})

    def test_scenario(self):
        r = self.calculer(("cout", 2000), ("vente_esperee", 5900))
        self.assertEqual(r["reste_sans_vente"], 18000)
        self.assertEqual(r["ventes_esperees_non_creditees"], 5900)

    def test_pas_de_depassement(self):
        with self.assertRaises(ValueError):
            self.calculer(("vente_esperee", 50000), ("cout", 20100))

    def test_montant_negatif(self):
        with self.assertRaises(ValueError):
            self.calculer(("cout", -100))

    def test_enveloppe_exacte(self):
        self.assertEqual(self.calculer(("cout", 20000))["reste_sans_vente"], 0)
