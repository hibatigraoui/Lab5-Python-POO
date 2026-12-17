# Importation du module pour enregistrer les erreurs
import logging


# Configuration du fichier de journalisation
logging.basicConfig(
    filename="erreurs.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# Classe principale des exceptions financières
class TransactionException(Exception):
    def __init__(self, message):
        super().__init__(message)


# Exception pour un solde insuffisant
class SoldeInsuffisantException(TransactionException):
    pass


# Exception pour un montant négatif ou nul
class MontantNegatifException(TransactionException):
    pass


# Classe CompteBancaire
class CompteBancaire:
    def __init__(self, nom, solde=0):
        if solde < 0:
            raise MontantNegatifException(
                "Le solde initial ne peut pas être négatif."
            )

        self.nom = nom
        self.solde = solde

    # Méthode pour déposer de l'argent
    def deposer(self, montant):
        try:
            if montant <= 0:
                raise MontantNegatifException(
                    "Le montant du dépôt doit être positif."
                )

            self.solde += montant
            print("Dépôt effectué avec succès.")

        except TransactionException as e:
            logging.error(f"Erreur de dépôt : {e}")
            raise

    # Méthode pour retirer de l'argent
    def retirer(self, montant):
        try:
            if montant <= 0:
                raise MontantNegatifException(
                    "Le montant du retrait doit être positif."
                )

            if montant > self.solde:
                raise SoldeInsuffisantException(
                    "Solde insuffisant pour ce retrait."
                )

            self.solde -= montant
            print("Retrait effectué avec succès.")

        except TransactionException as e:
            logging.error(f"Erreur de retrait : {e}")
            raise

    # Méthode pour afficher le compte
    def afficher(self):
        print(f"Compte: {self.nom}, Solde: {self.solde}€")
