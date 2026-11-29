patient = ("P001", "Ahmed", 25, 1.75, 70.5) 
print(patient)

print("l'idantifiant: ",patient[0])
print("le nom: ",patient[1])
print("L'age: ",patient[2])
print(f"la taille={patient[3]} m, le poids={patient[4]} Kg")

print("le nombre d'élèments=",len(patient))

A=patient.count("Ahmed")
if A!=0:
    print("le nom est exist")
else:
    print("Nom pas existe")    

#patient[2]=19 === tuple ne pas étre changée   