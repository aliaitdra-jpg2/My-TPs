rapport = """Patient : AhmedExamen : ECGFrequence cardiaque : 78Resultat : Normal"""

print("Rapport complet :")
print(rapport)

print(f"\nNombre de caractères : {len(rapport)}")
print(f"Nombre d'occurrences de 'ECG' : {rapport.count('ECG')}")
print(f"Contient 'Normal' : {'Normal' in rapport}")

nouveau_rapport = rapport.replace("Normal", "À vérifier")
print(f"Nouveau rapport : {nouveau_rapport}")

lignes = rapport.splitlines()
print(f"Lignes du rapport : {lignes}")