import logging

from csv_reader import (
    charger_csv,
    CsvException,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException
)


# Configuration du fichier de journalisation
logging.basicConfig(
    filename="erreurs.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def main():

    try:
        # Charger les articles
        articles = charger_csv("articles.csv")

        print("Importation réussie !")
        print("\nListe des articles :")

        for article in articles:
            print(
                f"ID : {article['id']} | "
                f"Nom : {article['nom']} | "
                f"Prix : {article['prix']} €"
            )

    except FichierIntrouvableException as e:
        print("Erreur :", e)
        logging.error(e)

    except PrixNegatifException as e:
        print("Erreur :", e)
        logging.error(e)

    except LigneInvalideException as e:
        print("Erreur :", e)
        logging.error(e)

    except CsvException as e:
        print("Erreur CSV :", e)
        logging.error(e)


if __name__ == "__main__":
    main()
