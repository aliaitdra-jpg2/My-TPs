appareil_1 = (72, 75, 78, 80)
appareil_2 = (74, 76, 79, 82) 

print("les différences sont:")
for i in appareil_2:
	if i not in appareil_1:	
		print(i,end="  ")
print("\nles intersections sont:")
for i in appareil_2:
	if i in appareil_1:	
		print(i,end="   ")
print()

SA=appareil_1+appareil_2

print(appareil_1)
print(appareil_2)
M1=sum(appareil_1)/len(appareil_1)
M2=sum(appareil_2)/len(appareil_2)
if M1>M2:
	print("appareil_1 a la moyenne plus élevé")
else:
	print("appareil_2 a la moyenne plus élevé")
	

        

		
    