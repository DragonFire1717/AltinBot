import requests
from bs4 import BeautifulSoup
import os

# GitHub'ın "Sırlar" kutusundan şifreleri alacağız
TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")
HEDEF_MAKAS = 1.2 # %1.2'nin altındaysa haber ver

def telegram_gonder(mesaj):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    params = {"chat_id": TELEGRAM_CHAT_ID, "text": mesaj}
    requests.get(url, params=params)

def job():
    url = "https://altin.in/"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            soup = BeautifulSoup(response.content, "html.parser")
            
            alis_kutusu = soup.find(class_="midrow alis")
            satis_kutusu = soup.find(class_="midrow satis")
            
            if alis_kutusu and satis_kutusu:
                alis = float(alis_kutusu.text.strip())
                satis = float(satis_kutusu.text.strip())
                
                makas = satis - alis
                makas_yuzde = (makas / alis) * 100
                
                print(f"Kontrol Yapıldı: Makas %{makas_yuzde:.2f}")
                
                # Eğer makas hedeflediğimizden küçükse MESAJ AT
                if makas_yuzde < HEDEF_MAKAS:
                    mesaj = (
                        f"🚨 ALIM FIRSATI! (Bulut Bot)\n\n"
                        f"📉 Makas: %{makas_yuzde:.2f}\n"
                        f"💰 Satış: {satis}\n"
                        f"💵 Alış: {alis}"
                    )
                    telegram_gonder(mesaj)
            else:
                print("Veri kutusu bulunamadı.")
        else:
            print("Siteye girilemedi.")
            
    except Exception as e:
        print(f"Hata: {e}")

if __name__ == "__main__":
    job()