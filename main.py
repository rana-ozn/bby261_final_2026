from rommenu import Menu
from scraper import etkinlikleri_getir, haberleri_getir


def etkinlikleri_listele():
    print("\n--- ETKİNLİKLER ---")
    etkinlikler = etkinlikleri_getir()

    if not etkinlikler:
        print("Etkinlik bulunamadı.")

    for i, e in enumerate(etkinlikler, 1):
        print(f"{i}. {e['baslik']} ({e['tarih']})")

    input("\nDevam etmek için Enter'a basın...")


def haberleri_listele():
    print("\n--- HABERLER ---")
    haberler = haberleri_getir()

    if not haberler:
        print("Haber bulunamadı.")

    for i, h in enumerate(haberler, 1):
        print(f"{i}. {h['baslik']}")
        print(f"   {h['ozet']}\n")

    input("\nDevam etmek için Enter'a basın...")


def cikis():
    print("Uygulama kapatılıyor...")
    exit()


menu = Menu("Hacettepe Üniversitesi Bilgi Sistemi")

menu.add_option("Etkinlikleri Listele", etkinlikleri_listele)
menu.add_option("Haberleri Listele", haberleri_listele)
menu.add_option("Uygulamayı Kapat", cikis)

menu.run()
