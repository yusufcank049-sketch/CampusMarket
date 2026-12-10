urunler={
  {"Kahve",45,20},
  {"Sandviç",75,15},
  {"Su",10,50},
  {"Cikolata",30,4},
}

for urun in urunler:
  print(urun[2],urun[1],urun[2],"adet")
if urun[2]<5:
  print("Kritik stok")
def satis_yap():
ad = input("Ürün adı")
adet=int(input("satis miktarı:"))
for urun in urunler:
  if urun[0]==ad:
    if 0 adet <= urun[2]:
    urun[2]-= adet
    return adet*urun[1]
  else:
    print("Gecersiz miktar veya yatersiz stok!")
    return 0 
print("Urun buulunamadı")
return 0 
toplam_gelir=0
for i in range(3):
  toplam_gelir += satis_yap()
  print("Toplam gelir:",toplam_gelir,"TL")

def rapor_olustur():
  with open("rapor.txt","w",encoding="utf-8") as dosya:
    dosya.wrtite("MARKET SATIS RAPORU \n")

for urun in urunler:
  dosya.write(f"{urun[0]}: {urun[2]} adet kaldi \n")

dosya.write(f"Toplam gelir:{toplam_gelir} TL")

print("Rapor oluşturuldu.")
rapor_oluştur()
