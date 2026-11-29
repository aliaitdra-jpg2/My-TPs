#les listes:

éq= ["ECG", "IRM", "Scanner", "Échographe", "Moniteur multiparamétrique"] 
print(éq)
éq.append( "Défibrillateur")
éq.remove("Scanner")
N=éq.count("ECG")
if N!=0:
    print("ECG existe")
else:
    print("pas existe")

print("les équipements dont le nom contient plus de 8 caractères sont: ")
for i in éq:
    if len(i)>8:
        print(i,end=",")

print("le nombre d'équipements=",len(éq))

Equipement=éq.copy()
print(éq)
print(Equipement)