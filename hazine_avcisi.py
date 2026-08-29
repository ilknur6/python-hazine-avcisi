import random
import math


# Oyuncu bilgileri
oyuncu_adi = input("Karakterinin adı: ").strip().title()

can = 100
altin = 0
iksir = 3
tur = 1

# Bölgeler
bolgeler = ["Orman", "Mağara", "Köy", "Dağ", "Kale"]

# Düşmanlar
dusmanlar = ["Goblin", "İskelet", "Haydut", "Kurt"]

# Oyun boyunca tutulacak listeler
ziyaret_edilen_bolgeler = []
bulunan_altinlar = []
oyun_gecmisi = []

bulunan_iksir_sayisi = 0
karsilasilan_dusman_sayisi = 0
karsilasilan_tuzak_sayisi = 0


# Oyuncunun durumunu gösteren fonksiyon
def durum_goster(ad, can, altin, iksir, tur):
    print("\n======= DURUM =======")
    print("Oyuncu:", ad)
    print("Can:", can, "/ 100")
    print("Altın:", altin)
    print("İksir:", iksir)
    print("Tur:", tur)


# Bölgeleri gösteren fonksiyon
def bolgeleri_goster(bolgeler):
    print("\n======= BÖLGELER =======")

    for i in range(len(bolgeler)):
        print(i + 1, "-", bolgeler[i])


# İksir kullanma fonksiyonu
def iksir_kullan(can, iksir):

    if iksir > 0:

        if can < 100:
            can += 25

            if can > 100:
                can = 100

            iksir -= 1

            print("\nİksir kullandın.")
            print("+25 Can")
            print("Can:", can)
            print("İksir:", iksir)

        else:
            print("\nCanın zaten 100.")

    else:
        print("\nKullanabileceğin iksir yok.")

    return can, iksir


# Başlangıç ekranı
print("\n==============================")
print("        HAZİNE AVCISI")
print("==============================")

print("\nOyuncu:", oyuncu_adi)
print("Can:", can)
print("Altın:", altin)
print("İksir:", iksir)
print("Tur:", tur)

print("\nMaceraya hoş geldin!")
print("100 altın toplamaya çalış.")


# Ana oyun döngüsü
while can > 0 and altin < 100:

    print("\n==============================")
    print("Tur:", tur)
    print("==============================")

    print("\n1 - Bölgeye git")
    print("2 - İksir kullan")
    print("3 - Durumumu göster")
    print("4 - Oyundan çık")

    menu_secimi = input("\nSeçimin: ").strip()

    # Bölgeye git
    if menu_secimi == "1":

        bolgeleri_goster(bolgeler)

        secim = input("\nGitmek istediğin bölgeyi seç: ").strip()

        if secim.isdigit():

            secim = int(secim)

            if 1 <= secim <= len(bolgeler):

                bolge = bolgeler[secim - 1]

                print("\n", bolge, "bölgesine gittin.")

                ziyaret_edilen_bolgeler.append(bolge)

                # 1-5 arasında rastgele olay
                olay = random.randint(1, 5)

                # 1 - Altın
                if olay == 1:

                    bulunan_altin = random.randint(5, 30)

                    altin += bulunan_altin
                    bulunan_altinlar.append(bulunan_altin)

                    olay_adi = "Altın"

                    print("\nBir sandık buldun!")
                    print("+", bulunan_altin, "altın")
                    print("Toplam altın:", altin)

                # 2 - Düşman
                elif olay == 2:

                    dusman = random.choice(dusmanlar)

                    # math modülü de kullanılmış oluyor
                    hasar = math.ceil(random.uniform(10, 25))

                    can -= hasar

                    if can < 0:
                        can = 0

                    karsilasilan_dusman_sayisi += 1
                    olay_adi = "Düşman"

                    print("\nBir", dusman, "saldırdı!")
                    print(hasar, "hasar aldın.")
                    print("Can:", can)

                # 3 - Tuzak
                elif olay == 3:

                    hasar = random.randint(5, 20)

                    can -= hasar

                    if can < 0:
                        can = 0

                    karsilasilan_tuzak_sayisi += 1
                    olay_adi = "Tuzak"

                    print("\nBir tuzağa yakalandın!")
                    print(hasar, "hasar aldın.")
                    print("Can:", can)

                # 4 - İksir
                elif olay == 4:

                    iksir += 1
                    bulunan_iksir_sayisi += 1
                    olay_adi = "İksir"

                    print("\nBir sağlık iksiri buldun!")
                    print("İksir:", iksir)

                # 5 - Hiçbir şey olmadı
                else:

                    olay_adi = "Hiçbir şey"

                    print("\nBu bölgede hiçbir şey olmadı.")

                # İç içe liste ile oyun geçmişini kaydet
                oyun_gecmisi.append(
                    [tur, bolge, olay_adi]
                )

                tur += 1

            else:
                print("\nGeçersiz bölge seçtin.")

        else:
            print("\nGeçersiz seçim yaptın.")

    # İksir kullan
    elif menu_secimi == "2":

        can, iksir = iksir_kullan(can, iksir)

    # Durumu göster
    elif menu_secimi == "3":

        durum_goster(
            oyuncu_adi,
            can,
            altin,
            iksir,
            tur
        )

    # Oyundan çık
    elif menu_secimi == "4":

        print("\nOyundan çıkıyorsun.")
        break

    else:
        print("\nGeçersiz seçim yaptın.")


# Kazanma durumu
if altin >= 100:

    print("\n==============================")
    print("TEBRİKLER", oyuncu_adi.upper() + "!")
    print("==============================")

    print("\nHazineyi buldun!")
    print("Toplam Altın:", altin)
    print("Kalan Can:", can)
    print("Toplam Tur:", tur - 1)


# Kaybetme durumu
elif can <= 0:

    print("\n==============================")
    print("MACERA SONA ERDİ")
    print("==============================")

    print("\nCanın tükendi.")
    print("Toplanan Altın:", altin)
    print("Toplam Tur:", tur - 1)


# Oyun geçmişi
print("\n======= MACERA GEÇMİŞİ =======")

for kayit in oyun_gecmisi:
    print(
        "Tur", kayit[0],
        "|", kayit[1],
        "|", kayit[2]
    )


# Ziyaret edilen bölgeler
print("\nZiyaret edilen bölgeler:")

for bolge in ziyaret_edilen_bolgeler:
    print("-", bolge)


# Son 3 ziyaret - slicing
print("\nSon 3 ziyaret:")

son_uc_bolge = ziyaret_edilen_bolgeler[-3:]

for bolge in son_uc_bolge:
    print("-", bolge)


# Altın istatistikleri
if len(bulunan_altinlar) > 0:

    print("\nBulunan altınlar:", bulunan_altinlar)
    print("Toplam bulunan altın:", sum(bulunan_altinlar))
    print("En büyük altın:", max(bulunan_altinlar))
    print("En küçük altın:", min(bulunan_altinlar))

else:
    print("\nHiç altın bulunamadı.")


# List comprehension
altin_olaylari = [
    kayit
    for kayit in oyun_gecmisi
    if kayit[2] == "Altın"
]

print("\nAltın bulunan tur sayısı:", len(altin_olaylari))


# Oyun sonu raporu
print("\n======== OYUN RAPORU ========")

print("\nOyuncu:", oyuncu_adi)
print("Toplam Tur:", tur - 1)
print("Toplanan Altın:", altin)
print("Kalan Can:", can)

print("\nZiyaret edilen bölge sayısı:", len(ziyaret_edilen_bolgeler))
print("Bulunan iksir:", bulunan_iksir_sayisi)
print("Karşılaşılan düşman:", karsilasilan_dusman_sayisi)
print("Karşılaşılan tuzak:", karsilasilan_tuzak_sayisi)

if len(bulunan_altinlar) > 0:
    print("En büyük bulunan altın:", max(bulunan_altinlar))
    print("En küçük bulunan altın:", min(bulunan_altinlar))

print("\nSon 3 ziyaret:")

for bolge in son_uc_bolge:
    print("-", bolge)

print("\n==============================")      
