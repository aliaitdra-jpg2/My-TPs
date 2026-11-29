#les listes:

from re import A


patient_A = [36.8, 37.2, 37.0, 36.9] 
patient_B = [37.1, 38.0, 37.5, 37.3] 

P=patient_A + patient_B
M=sum(P)/len(P)
print("M=",M)

VMAX=max(P)
VMIN=min(P)
print(f"Max={VMAX}, Min={VMIN}")

print(" les mesures supérieures à 37.5 sont: ")
for i in P:
    if i > 37.5:
        print(i)

P.sort()
patients=P.copy()
print(patients)



