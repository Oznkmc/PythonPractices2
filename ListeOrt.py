sayilar=[12, 4, 9, 25, 30, 7, 18]
toplam=0
sayilar2=[]
for i in sayilar:
    toplam+=i
ort=toplam/len(sayilar)
for a in range(0,len(sayilar)):
    if(sayilar[a]>ort):
        sayilar2.append(sayilar[a])
print(sayilar2)
print(ort)