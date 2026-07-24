import numpy as np

# Ouvrir le fichier CSV
fichier = open("loan.csv", "r")

# Lire les données avec NumPy
data = np.genfromtxt(
    fichier,
    delimiter=",",
    names=True,
    dtype=None,
    encoding="utf-8"
)

# Fermer le fichier
fichier.close()

# Récupérer la colonne des montants des prêts
# Remplacez "LoanAmount" par le nom exact de votre colonne si nécessaire.
loan_amounts = data["LoanAmount"]

# Calcul des statistiques
moyenne = np.mean(loan_amounts)
mediane = np.median(loan_amounts)
ecart_type = np.std(loan_amounts)

# Affichage des résultats
print("Moyenne :", moyenne)
print("Médiane :", mediane)
print("Écart type :", ecart_type)