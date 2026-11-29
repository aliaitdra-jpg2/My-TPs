groupe_A = {"Python", "C", "SQL", "Git"}
groupe_B = {"Python", "Java", "SQL", "Linux"}

Cm=groupe_A.intersection(groupe_B)
print(" les compétences communes:",Cm)
CA=groupe_A.difference(groupe_B)
print("les compétences propres au groupe A:",CA)
CB=groupe_B.difference(groupe_A)
print("les compétences propres au groupe B:",CB)
TC=groupe_A.union(groupe_B)
print("les compétences disponibles sont:",TC)
if CB != "":
    print(" le groupe A ne possède pas toutes les compétences du groupe B.")
else:
    print(" le groupe A possède toutes les compétences du groupe B.")