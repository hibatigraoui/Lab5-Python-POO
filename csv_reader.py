import csv
import os


# Classe principale des exceptions CSV
class CsvException(Exception):
    def __init__(self, message):
        super().__init__(message)


# Exception si le fichier est introuvable
class FichierIntrouvableException(CsvException):
    pass


# Exception si une ligne est incorrecte
class LigneInvalideException(CsvException):
    pass


# Exception si le prix est négatif ou nul
class PrixNegatifException(CsvException):
    pass


# Fonction pour lire et valider le fichier CSV
def charger_csv(chemin):

    articles = []

    # Vérifier si le fichier existe
    if not os.path.isfile(chemin):
        raise FichierIntrouvableException(
            f"Le fichier '{chemin}' est introuvable."
        )

    # Ouvrir le fichier CSV
    try:
        with open(chemin, "r", encoding="utf-8", newline="") as fichier:

            lecteur = csv.reader(fichier, delimiter=";")

            for numero_ligne, ligne in enumerate(lecteur, start=1):

                # Ignorer les lignes vides
                if not ligne or all(colonne.strip() == "" for colonne in ligne):
                    continue

                # Ignorer l'en-tête du fichier
                if numero_ligne == 1 and [c.strip().lower() for c in ligne] == ["id", "nom", "prix"]:
                    continue
                
                # Vérifier le nombre de colonnes
                if len(ligne) != 3:
                    raise LigneInvalideException(
                        f"Ligne {numero_ligne} : exactement 3 colonnes sont nécessaires."
                    )

                identifiant = ligne[0].strip()
                nom = ligne[1].strip()
                prix_texte = ligne[2].strip()

                # Vérifier les champs obligatoires
                if not identifiant or not nom or not prix_texte:
                    raise LigneInvalideException(
                        f"Ligne {numero_ligne} : une colonne est vide."
                    )

                # Vérifier que le prix est numérique
                try:
                    prix = float(prix_texte)
                except ValueError:
                    raise LigneInvalideException(
                        f"Ligne {numero_ligne} : le prix doit être numérique."
                    )

                # Vérifier que le prix est positif
                if prix <= 0:
                    raise PrixNegatifException(
                        f"Ligne {numero_ligne} : le prix doit être supérieur à zéro."
                    )

                # Ajouter l'article à la liste
                article = {
                    "id": identifiant,
                    "nom": nom,
                    "prix": prix
                }

                articles.append(article)

    except UnicodeDecodeError as e:
        raise LigneInvalideException(
            "Le fichier CSV ne possède pas un encodage UTF-8 valide."
        ) from e

    return articles
