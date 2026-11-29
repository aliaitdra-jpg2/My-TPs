ID = ["EQ001","EQ002", "EQ003","EQ002","EQ004","EQ001","EQ005", "EQ003"]
En=set(ID)
print("les identifiants uniques:",ID)
print("le nombre d'identifiants uniques=",len(En))
if len(En)>len(ID):
    print("l'ensemble est plud grand que la liste")
elif len(En)<len(ID):
    print("la liste est plud grand que l'ensemble")
else:
    len(En)==len(ID)
    print("l'ensemble est égale la liste") 

S=""
for i in ID:
    if i not in S:
        N=ID.count(i)
        S+=i
        if N>1 :
            print(i,"apparait plusieurs fois")  
