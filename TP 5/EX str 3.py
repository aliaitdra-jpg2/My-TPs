phrase = input("Saisissez une phrase relative au domaine biomédical : ")

print(f"\nEn majuscules : {phrase.upper()}")
print(f"En minuscules : {phrase.lower()}")
print(f"Nombre de caractères : {len(phrase)}")

mots = phrase.split()
print(f"Nombre de mots : {len(mots)}")

voyelles = "aeiouyàâäéèêëîïôöùûüÿ"
nombre_voyelles = sum(1 for caractere in phrase.lower() if caractere in voyelles)
print(f"Nombre de voyelles : {nombre_voyelles}")

print("Mots séparément :")
for mot in mots:
    print(mot)

if mots:
    mot_plus_long = max(mots, key=len)
    print(f"Mot le plus long : {mot_plus_long}")
else:
    print("Aucun mot saisi.")