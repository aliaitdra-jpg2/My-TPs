# 1. Afficher tous les équipements.
equipements = {
    "ECG001": "Fonctionnel",
    "IRM001": "En maintenance",
    "SCN001": "Fonctionnel",
    "ECH001": "Hors service",
}
print("Tous les équipements :", equipements)

# 2. Afficher l'état de l'équipement "IRM001".
print('État de l’équipement "IRM001" :', equipements["IRM001"])

# 3. Ajouter un nouvel équipement "DEF001" avec l'état "Fonctionnel".
equipements["DEF001"] = "Fonctionnel"

# 4. Modifier l'état de "ECH001" en "En maintenance".
equipements["ECH001"] = "En maintenance"

# 5. Supprimer l'équipement "SCN001".
del equipements["SCN001"]

# 6. Afficher uniquement les équipements fonctionnels.
print("Les équipements fonctionnels sont :")
NT = 0 
NF= 0
for key, value in equipements.items():
    if value == "Fonctionnel":
        NF += 1
        print(key, ":", value)
    NT += 1

# 7. Compter le nombre total d'équipements.
print("Nombre total d'équipements :", NT)

# 8. Compter le nombre d'équipements fonctionnels.
print("Nombre d'équipements fonctionnels :", NF)
