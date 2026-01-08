import requests
from bs4 import BeautifulSoup


def etkinlikleri_getir():
    """
    Hacettepe Üniversitesi etkinliklerini web sitesinden çeker.
    Metin tabanlı başlıklar döndürür.
    """
    url = "https://etkinlikler.hacettepe.edu.tr/"
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")

    etkinlikler = []

    # Etkinlik başlıkları genelde link (<a>) içindedir
    for a in soup.find_all("a"):
        text = a.get_text(strip=True)
        if text and len(text) > 30:
            etkinlikler.append({
                "baslik": text,
                "tarih": "Tarih bilgisi web sayfasında"
            })

    return etkinlikler[:10]


def haberleri_getir():
    """
    Hacettepe Gazetesi haberlerini RSS üzerinden çeker.
    JavaScript problemi olmadığı için güvenlidir.
    """
    url = "https://gazete.hacettepe.edu.tr/rss.xml"
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "xml")

    haberler = []

    for item in soup.find_all("item"):
        baslik = item.find("title")
        tarih = item.find("pubDate")

        haberler.append({
            "baslik": baslik.text.strip() if baslik else "Başlık yok",
            "ozet": tarih.text.strip() if tarih else "Tarih bilgisi yok"
        })

    return haberler[:10]
