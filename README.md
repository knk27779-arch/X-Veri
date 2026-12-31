# 🚀 X - V E R I

**SQLi • IP Logger • Scraper • Crawler • Site Edit • Local DB Test • Wi-Fi Audit**

---

## ⚠️ ÖNEMLİ UYARI: VPN ZORUNLUDUR!
Bu aracı çalıştırmadan önce **VPN açmanız gerekmektedir**.  
VPN/Proxy tespit edilmezse araç otomatik olarak kapanır.

---

## 🚀 Nasıl Çalıştırılır? (Termux)

### 1. Termux'u İndirin
Google Play veya F-Droid üzerinden Termux'u kurun.

### 2. Tek Komutla Kur ve Başlat:
Aşağıdaki komutu kopyalayıp Termux'a yapıştırın ve Enter'a basın:

pkg install python git -y && pip install requests colorama flask beautifulsoup4 -q && git clone https://github.com/knk27779-arch/X-Veri.git && cd X-Veri && python X-Veri.py

### 3. Güncelleme (Daha önce indirdiysen):
cd ~/X-Veri && git pull && python X-Veri.py

---

## 📖 Nasıl Kullanılır?
Program açıldığında karşınıza menü gelir. Bir işlem yapmak için numarayı yazıp Enter'a basın:

| No | Araç | Açıklama |
|---|---|---|
| **[1]** | SQL Injection Tara | URL parametrelerinde SQLi açar |
| **[2]** | IP Logger Başlat | Flask ile 5000 portunda IP kaydeder |
| **[3]** | Web Scraper | Başlık ve linkleri çeker |
| **[4]** | Web Scraper + Kaydet | Çıktıyı `.txt` dosyasına yazar |
| **[5]** | Web Crawler | Aynı domainde sayfaları gezer |
| **[6]** | Site Düzenle | Form POST/GET işlemi yapar |
| **[7]** | Yerel DB Test | SQLite tablo listeler/siler |
| **[8]** | Wi-Fi Denetim | Bağlı ağ ve yerel cihazları tarar |
| **[9]** | Logları Görüntüle | Ziyaretçi kayıtlarını gösterir |
| **[10]** | Logları Temizle | Log dosyasını sıfırlar |
| **[11]** | User-Agent Değiştir | Sabit veya rastgele UA seçer |
| **[0]** | Çıkış | Araçtan çıkar |

---

## 🔐 VPN Nasıl Açılır?
- **Android:** Play Store'dan ProtonVPN, Turbo VPN veya 1.1.1.1 indirip bağlanın.
- **Termux içinden:** pkg install openvpn ile VPN bağlanabilirsiniz.
- VPN açık değilse araç açılmaz ve "VPN/Proxy tespit edilmedi" hatası verir.

---

## 📌 Sık Karşılaşılan Sorunlar
- **ModuleNotFoundError:** pip install requests colorama flask beautifulsoup4 komutunu çalıştırın.
- **VPN hatası:** VPN açıp tekrar deneyin.
- **Wi-Fi çalışmıyor:** pkg install termux-api kurun ve termux-wifi-enable true yapın.
- **Kod güncellenmiyor:** cd ~/X-Veri && git pull yapın.

---

## 📢 Sponsor & İletişim
- **Telegram:** https://t.me/darkkanal7
- **Admin:** @zarkaCPT

---

## ⚖️ Yasal Uyarı
Bu araç yalnızca eğitim ve yasal sızma testi amacıyla geliştirilmiştir. İzinsiz hedeflerde kullanımı suçtur.
