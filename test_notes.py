import unittest
from unittest.mock import patch

from notes import LIMITE, graphique, lire_notes, qualifier


class NotesTest(unittest.TestCase):
    def lancer(self, *saisies):
        with patch("builtins.print"):
            with patch("builtins.input", side_effect=list(saisies)):
                return lire_notes()

    def test_stop(self):
        self.assertListEqual(self.lancer("15", "8", "STOP"), [15, 8])

    def test_saisies_rejetees(self):
        resultat = self.lancer("abc", "25", "-1", "", "12,5", "stop")
        self.assertListEqual(resultat, [12.5])

    def test_limite(self):
        saisies = ["10"] * (LIMITE + 5)
        self.assertEqual(len(self.lancer(*saisies)), LIMITE)

    def test_qualifications(self):
        scores = (9.99, 10, 12, 14, 16)
        voulu = ["Insuffisant", "Passable", "Assez bien",
                 "Bien", "Très bien"]
        self.assertEqual([qualifier(s) for s in scores], voulu)

    def test_graphique(self):
        self.assertEqual(graphique(0), "░" * 20)
        self.assertEqual(graphique(20), "█" * 20)
        self.assertEqual(len(graphique(12.5)), 20)


if __name__ == "__main__":
    unittest.main()
