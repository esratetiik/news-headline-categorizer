import requests
from bs4 import BeautifulSoup

URL = "https://www.ntv.com.tr/" 

haber_listesi = [] 

print(">>> Program çalışmaya başladı...")
try:
    response = requests.get(URL, timeout=10)
    response.raise_for_status() 
    print(f">>> Bağlantı başarılı! '{URL}' adresinden veri çekildi.")
   
    soup = BeautifulSoup(response.content, "html.parser")

    haber_kartlari= soup.find_all('div', class_="category-multiple-item ")

    for kart in haber_kartlari:
        baslik_etiketi = kart.find('h3', class_="card-text")
        link_etiketi = kart.find('a', class_= "card-text-link text-elipsis-3")

        if baslik_etiketi and link_etiketi:
            baslik_metni = baslik_etiketi.get_text(strip=True)

            link_url = link_etiketi['href']

            #kısaltılmış linkleri düzenleme 
            if not link_url.startswith('http'):
                link_url = "https://www.ntv.com.tr" + link_url

            haber_listesi.append({
                'baslik': baslik_metni,
                'link' : link_url
            })
    
    
    print("\n--- ÇEKİLEN HABER BAŞLIKLARI VE LİNKLERİ ---\n")
    if not haber_listesi:
        print("!!! Haber başlığı bulunamadı. Lütfen class isimlerini kontrol et.")
    else:
        for index, haber in enumerate(haber_listesi):
            print(f"Haber {index + 1}:")
            print(f"  Başlık: {haber['baslik']}")
            print(f"  Link: {haber['link']}\n")


except requests.exceptions.RequestException as e:
    print(f"Siteye bağlanırken bir hata oluştu: {e}")

print(f">>> Toplam {len(haber_listesi)} adet haber başlığı bulundu.")
print(">>> Program çalışmayı bitirdi.")
