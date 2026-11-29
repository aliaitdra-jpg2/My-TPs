patients = { "P001": { "nom": "Ahmed", "age": 25, "temperature": 37.1 }, "P002": {
"nom": "Sara", "age": 30, "temperature": 36.8 }, "P003": { "nom": "Youssef",
"age": 40, "temperature": 37.5 }}
print("les informations de tous les patients=",patients)
print("le nom de P002=",patients["P002"]["nom"])
print("la température de P003=",patients["P003"]["temperature"])
patients["P004"]={"nom":"Brahim","age":22,"temperature":37.4}
patients["P001"]["age"] = 26

ST=0
T=0
for patient in patients.values():
    for key, value in patient.items():
        if key == "temperature":
            ST+=value
            T+=1
TM=ST/T
print("la température moyenne=",TM) 

NTP=0
for key in patients.keys():
    NTP+=1
    if patients[key]["temperature"] > 37.0:
        print(key)

print("le nombre totale de patients =",NTP)


