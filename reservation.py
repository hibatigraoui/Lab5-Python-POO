import logging
from collections import deque


# Configuration du journal
logging.basicConfig(
    filename="reservations.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force=True
)


# Classe principale des exceptions
class ReservationException(Exception):
    def __init__(self, message):
        super().__init__(message)


# Exceptions personnalisées
class CapaciteDepasseeException(ReservationException):
    pass


class NombreInvalideException(ReservationException):
    pass


class NomClientInvalideException(ReservationException):
    pass


# Classe Evenement
class Evenement:

    compteur = 0

    def __init__(self, nom, capacite):
        if not isinstance(capacite, int) or isinstance(capacite, bool) or capacite <= 0:
            raise NombreInvalideException(
                "La capacité doit être un entier positif."
            )

        self.nom = nom
        self.capacite = capacite
        self.places_reservees = 0

        # Liste des réservations confirmées
        self.reservations = []

        # File d'attente
        self.file_attente = deque()

    def reserver(self, nom_client, nb_places):

        try:
            # Vérification du nom
            if not isinstance(nom_client, str) or not nom_client.strip():
                raise NomClientInvalideException(
                    "Nom du client requis."
                )

            # Vérification du nombre de places
            if not isinstance(nb_places, int) or isinstance(nb_places, bool) or nb_places <= 0:
                raise NombreInvalideException(
                    "Nombre de places invalide."
                )

            # Vérification de la capacité
            if self.places_reservees + nb_places > self.capacite:

                # Ajouter le client à la file d'attente
                self.file_attente.append((nom_client.strip(), nb_places))

                raise CapaciteDepasseeException(
                    "Capacité dépassée. Client ajouté à la file d'attente."
                )

            # Génération d'un identifiant unique
            Evenement.compteur += 1
            identifiant = Evenement.compteur

            # Enregistrement de la réservation
            reservation = {
                "id": identifiant,
                "client": nom_client.strip(),
                "places": nb_places
            }

            self.reservations.append(reservation)
            self.places_reservees += nb_places

            message = (
                f"Réservation confirmée pour {nom_client.strip()} "
                f"({nb_places} places). ID : {identifiant}"
            )

            print(message)
            logging.info(message)

        except ReservationException as e:
            print("Erreur :", e)
            logging.error(
                f"Tentative échouée pour {nom_client!r} : {e}"
            )
            raise

    # Afficher les informations de l'événement
    def afficher(self):
        print(
            f"\nÉvénement : {self.nom} — "
            f"{self.places_reservees}/{self.capacite} places réservées"
        )

    # Afficher la file d'attente
    def afficher_file_attente(self):
        print("\n--- File d'attente ---")

        if not self.file_attente:
            print("Aucun client en attente.")
        else:
            for client, places in self.file_attente:
                print(f"{client} : {places} place(s)")

    # Afficher les réservations confirmées
    def afficher_reservations(self):
        print("\n--- Réservations confirmées ---")

        for reservation in self.reservations:
            print(
                f"ID : {reservation['id']} | "
                f"Client : {reservation['client']} | "
                f"Places : {reservation['places']}"
            )


# Programme principal
if __name__ == "__main__":

    event = Evenement("Concert", 5)

    # Réservations normales
    event.reserver("Alice", 2)
    event.reserver("Bob", 2)

    # Tentative qui dépasse la capacité
    try:
        event.reserver("Charlie", 2)
    except CapaciteDepasseeException:
        pass

    # Tentative avec un nom vide
    try:
        event.reserver("", 1)
    except NomClientInvalideException:
        pass

    # Affichage
    event.afficher()
    event.afficher_reservations()
    event.afficher_file_attente()
