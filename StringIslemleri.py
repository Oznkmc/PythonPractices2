cumle = input("Bir cümle girin: ")
kelimeler = cumle.split()

kelimelerbuyuk = [kelime.capitalize() for kelime in kelimeler]
yenicumle = " ".join(kelimelerbuyuk)

print("yeni cümle:", yenicumle)
