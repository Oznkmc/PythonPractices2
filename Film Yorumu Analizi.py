
yorumlist = []
iyisay = 0
devam = True

while devam:
    yorum = input("Yorum Giriniz (çıkmak için 'q'): ")
    if yorum.lower() == "q":
        devam = False
    else:
        yorumlist.append(yorum)
        kelimeler = yorum.split()
        if any(a == "iyi" for a in kelimeler):
            iyisay += 1

if yorumlist:
    en_uzun =  yorumlist[0]
    en_kisa = yorumlist[0]
    for yorum in yorumlist:
        if len(yorum) > len(en_uzun):
            en_uzun = yorum
        if len(yorum) < len(en_kisa):
            en_kisa = yorum

print("Yorumlar:", yorumlist)
print("İyi Sayısı:", iyisay)
print("En uzun yorum:", en_uzun)
print("En kısa yorum:", en_kisa)
