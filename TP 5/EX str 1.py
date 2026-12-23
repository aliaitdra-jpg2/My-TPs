identifiant = " p001-2026 "

print(f"Chaîne initiale : '{identifiant}'")

identifiant = identifiant.strip()
identifiant = identifiant.upper()
identifiant = identifiant.replace("-", "_")

print(f"Commence par 'P001' : {identifiant.startswith('P001')}")
print(f"Contient '2026' : {'2026' in identifiant}")
print(f"Résultat final : {identifiant}")