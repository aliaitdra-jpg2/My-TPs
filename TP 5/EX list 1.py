#les listes

T=[36.8, 37.1, 37.5, 38.2, 37.9, 37.4]
print(T)
print(T[0])
print(T[-1])
print(T[2])
T.append(37.2)
T[1]=37.0
T.remove(38.2)
NT=len(T)
print("le nombre des températures enregistrés est=",NT)
M=sum(T)/NT
TMAX=max(T)
TMIN=min(T)
print(f"température maximale={TMAX}, température minimale={TMIN}")
print("les températures supérieures à 37.5 sont")
for i in T:
    if i>37.5:
        print(i,end="\t")


