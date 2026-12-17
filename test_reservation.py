import unittest

from reservation import (
    Evenement,
    CapaciteDepasseeException,
    NombreInvalideException,
    NomClientInvalideException
)


class TestReservation(unittest.TestCase):

    def setUp(self):
        # Créer un nouvel événement avant chaque test
        self.event = Evenement("Concert", 5)

    def test_reservation_reussie(self):
        self.event.reserver("Alice", 2)

        self.assertEqual(self.event.places_reservees, 2)

    def test_nom_client_invalide(self):
        with self.assertRaises(NomClientInvalideException):
            self.event.reserver("", 2)

    def test_nombre_places_invalide(self):
        with self.assertRaises(NombreInvalideException):
            self.event.reserver("Alice", 0)

    def test_capacite_depassee(self):
        self.event.reserver("Alice", 5)

        with self.assertRaises(CapaciteDepasseeException):
            self.event.reserver("Bob", 1)

    def test_file_attente(self):
        self.event.reserver("Alice", 5)

        try:
            self.event.reserver("Bob", 2)
        except CapaciteDepasseeException:
            pass

        self.assertEqual(len(self.event.file_attente), 1)

    def test_identifiant_unique(self):
        self.event.reserver("Alice", 1)
        self.event.reserver("Bob", 1)

        id1 = self.event.reservations[0]["id"]
        id2 = self.event.reservations[1]["id"]

        self.assertNotEqual(id1, id2)


if __name__ == "__main__":
    unittest.main()
