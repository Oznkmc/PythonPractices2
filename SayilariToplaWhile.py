
sayi=1
topla=0
liste=[]
while(sayi!=0):
    sayi=(int)(input("Sayı Giriniz:"))
    topla+=sayi
    liste.append(sayi)
print("Ortalama:",(topla/len(liste)))
print("Toplam:",topla)