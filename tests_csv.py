import unittest
import os
import tempfile

from csv_reader import (
    charger_csv,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException
)


class TestCSV(unittest.TestCase):

    def setUp(self):
        # Créer un fichier temporaire pour chaque test
        self.fichier = tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            suffix=".csv",
            delete=False
        )
        self.chemin = self.fichier.name

    def tearDown(self):
        # Supprimer le fichier après chaque test
        self.fichier.close()

        if os.path.exists(self.chemin):
            os.remove(self.chemin)

    def test_csv_valide(self):
        self.fichier.write(
            "id;nom;prix\n"
            "1;Ordinateur;750.50\n"
            "2;Clavier;45.00\n"
            "3;Souris;20.00\n"
        )
        self.fichier.close()

        articles = charger_csv(self.chemin)

        self.assertEqual(len(articles), 3)
        self.assertEqual(articles[0]["nom"], "Ordinateur")
        self.assertEqual(articles[0]["prix"], 750.50)

    def test_fichier_introuvable(self):
        with self.assertRaises(FichierIntrouvableException):
            charger_csv("fichier_inexistant.csv")

    def test_prix_texte(self):
        self.fichier.write("1;Ordinateur;abc\n")
        self.fichier.close()

        with self.assertRaises(LigneInvalideException):
            charger_csv(self.chemin)

    def test_prix_negatif(self):
        self.fichier.write("1;Ordinateur;-50\n")
        self.fichier.close()

        with self.assertRaises(PrixNegatifException):
            charger_csv(self.chemin)

    def test_nombre_colonnes_invalide(self):
        self.fichier.write("1;Ordinateur\n")
        self.fichier.close()

        with self.assertRaises(LigneInvalideException):
            charger_csv(self.chemin)

    def test_ligne_vide(self):
        self.fichier.write(
            "1;Ordinateur;750.50\n"
            "\n"
            "2;Clavier;45.00\n"
        )
        self.fichier.close()

        articles = charger_csv(self.chemin)

        self.assertEqual(len(articles), 2)


if __name__ == "__main__":
    unittest.main()
