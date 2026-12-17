from compte_bancaire import (
    CompteBancaire,
    SoldeInsuffisantException,
    MontantNegatifException
)


# Création du compte
compte = CompteBancaire("Alice", 100)

compte.afficher()

# Test d'un dépôt normal
compte.deposer(50)
compte.afficher()

# Test d'un retrait normal
compte.retirer(30)
compte.afficher()


# Test d'un retrait supérieur au solde
try:
    compte.retirer(200)

except SoldeInsuffisantException as e:
    print("Erreur :", e)


# Test d'un dépôt négatif
try:
    compte.deposer(-100)

except MontantNegatifException as e:
    print("Erreur :", e)


# Test d'un retrait négatif
try:
    compte.retirer(-50)

except MontantNegatifException as e:
    print("Erreur :", e)
