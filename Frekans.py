
metin=input("Metin Giriniz:")
count={}
for harf in metin:
    if harf in count:
        count[harf]+=1
    else:
        count[harf]=1
print(count)


