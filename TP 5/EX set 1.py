service_A = {"P001", "P002", "P003", "P004", "P005"} 
service_B = {"P003", "P004", "P006", "P007"} 

print("service_A",service_A )
print("service_B",service_B)

PAB=service_B.intersection(service_A)
print("les patients suivis par les deux services: ",PAB)

PA=service_A.difference(service_B)
print(" patients suivis uniquement par le service A :",PA)
PB=service_B.difference(service_A)
print(" patients suivis uniquement par le service B :",PB)
P=service_A.union(service_B)
print(f" tous les patients suivis par au moins un des deux services:{P}")

print(len(P))