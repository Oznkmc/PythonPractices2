
sifre = input("Şifre Giriniz: ")
dogruluk = True

if len(sifre) < 8:
    print("Şifreniz 8 karakterden küçük olamaz.")
    dogruluk = False

if not any(karakter.isupper() for karakter in sifre):
    print("Şifrenizde en az 1 adet büyük harf olmalı.")
    dogruluk = False

if not any(karakter.isdigit() for karakter in sifre):
    print("Şifrenizde en az 1 adet sayı olmalı.")
    dogruluk = False

if dogruluk:
    print("Şifreniz onaylandı!")
else:
    print("Şifreniz onaylanamadı!")
