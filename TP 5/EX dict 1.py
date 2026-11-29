patient = {
    "id": "P001",
    "nom": "Ahmed",
    "age": 25,
    "taille": 1.75,
    "poids": 70.5,
    "groupe_sanguin": "O+",
}

# 1. Afficher le dictionnaire complet
print("Dictionnaire complet :", patient)

# 2. Afficher le nom du patient
print("Nom :", patient["nom"])

# 3. Afficher son âge
print("Âge :", patient["age"])

# 4. Afficher son groupe sanguin
print("Groupe sanguin :", patient["groupe_sanguin"])

# 5. Modifier son poids
patient["poids"] = 72.0
print("Poids modifié :", patient["poids"])

# 6. Ajouter la clé « sexe »
patient["sexe"] = "M"

# 7. Supprimer la clé « taille »
del patient["taille"]

# 8. Afficher toutes les clés
print("Clés :", patient.keys())

# 9. Afficher toutes les valeurs
print("Valeurs :", patient.values())

# 10. Parcourir le dictionnaire
print("dictionnaire :")
for key, value in patient.items():
    print(f"{key} : {value}")