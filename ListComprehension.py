
liste=[]
for i in range(1,101):
    if(i%3==0 and i%5==0):
        liste.append((i**2))
print(liste)