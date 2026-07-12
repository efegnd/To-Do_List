class Gorev:
    def __init__(self, ad, onem):
        self.ad = ad               # görevin adı
        self.onem = onem           # önem derecesi (1-10)
        self.tamamlandi = False    # yeni bi görev her zaman tamamlanmamış başlar

    def tamamla(self):
        self.tamamlandi = True     # görev bittiğinde durumu değişir

    def durum_goster(self):
        if self.tamamlandi:
            isaret = "✓"
        else:
            isaret = " "
        print(f"[{isaret}] {self.ad} (Önem: {self.onem})")


class OtomasyonSistemi:
    def __init__(self, sistem_adi):
        self.sistem_adi = sistem_adi
        self.gorevler = []

    def gorev_ekle(self, ad, onem):
        yeni_gorev = Gorev(ad, onem)
        self.gorevler.append(yeni_gorev)
        print(f'"{ad}" görevi sisteme eklendi!')

    def gorevleri_listele(self):
        if not self.gorevler:
            print("Sistemde kayıtlı görev yok.")
        else:
            sirali_gorevler = sorted(self.gorevler, key=lambda gorev: gorev.onem, reverse=True)
            for gorev in sirali_gorevler:
                gorev.durum_goster()

    def gorev_tamamla(self, ad):
        bulundu = False
        for gorev in self.gorevler:
            if gorev.ad == ad:
                gorev.tamamla()
                bulundu = True
                print(f'"{ad}" görevi tamamlandı!')
                break
        if not bulundu:
            print(f'"{ad}" adında bir görev bulunamadı.')


sistem = OtomasyonSistemi("Yaz Planı Otomasyonu")

while True:
    print("\n======= YAZ PLANI OTOMASYONU =======")
    print("\n")
    print("1. Görev Ekle")
    print("2. Görevleri Listele")
    print("3. Görev Tamamla")
    print("4. Çıkış")
    print("\n")
    secim = input("Seçiminiz: ")

    if secim == "1":
        ad = input("Eklenecek görev adı: ")
        onem = int(input("Önem derecesi (1-10): "))
        sistem.gorev_ekle(ad, onem)

    elif secim == "2":
        sistem.gorevleri_listele()

    elif secim == "3":
        ad = input("Tamamlanacak görev adı: ")
        sistem.gorev_tamamla(ad)

    elif secim == "4":
        print("Programdan çıkılıyor...")
        break

    else:
        print("Geçersiz seçim, tekrar deneyin!")