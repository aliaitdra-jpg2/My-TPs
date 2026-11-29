constantes = {"temperature": 37.2, "frequence_cardiaque": 78, "frequence_respiratoire": 16,
"saturation_oxygene": 98}
print("constantes=",constantes)
print("la température=",constantes["temperature"])
constantes.update({"frequence_cardiaque":82})
constantes[ "pression_arterielle"]=40
print("les clés et valeurs sont=")
for key, value in constantes.items():
    print(key, ":" ,value)

S=0
VACC=0
for value in constantes.values():
    if isinstance(value, (int, float)):
        S+=value
        VACC+=1
M=S/VACC 
print("la moyenne des valeurs numérique=",M) 

L=list(constantes.keys())
print(L)