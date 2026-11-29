#les listes:

Frq=[72, 75, 80, 78, 85, 90, 76, 82]
Frq.append(70)
Frq.sort()
print("liste par ordre croissant :",Frq)
Frq.sort(reverse=True)
print("liste par ordre décroissant :",Frq)
n=Frq.count(80)
print("80 est répeté ",n,"fois")

N=Frq.count(90)
if N==0:
    print("la fréquence 90 n'est pas existe")
else:
    print("la fréquence 90 existe",N,"fois")

F=[]
for j in Frq:
    if j>80:
        F.append(j)
print("la liste des fréquences>80 =")        
print(F)       

M=sum(Frq)/len(Frq)
print(f"M={M:.2f}")



