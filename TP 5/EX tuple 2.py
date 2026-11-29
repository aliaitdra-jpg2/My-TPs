resultat = ("ECG001", "Patient A", 78, "Normal")
I=resultat[0]
N=resultat[1]
F=resultat[2]
R=resultat[3]
print(I)
print(N)
print(F)
print(R)

I,N=N,I

Test = (N, F, R)
print(Test)

D=input("saisir la date de mesure")
Date=(D,)

RD=(Date+Test)
print(RD)