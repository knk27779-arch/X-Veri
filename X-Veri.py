#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os, sys, json, time, random, string, socket, sqlite3, datetime, subprocess, threading
from urllib.parse import urlparse, parse_qs, urlencode, urljoin
from collections import deque
try:
    import requests
    from colorama import init, Fore, Style
    from flask import Flask, request, render_template_string
    from bs4 import BeautifulSoup
except ImportError as e:
    print(f"[!] Eksik modul: {e}"); sys.exit(1)

init(autoreset=True)
R,G,Y,B,C,M,W = Fore.RED, Fore.GREEN, Fore.YELLOW, Fore.BLUE, Fore.CYAN, Fore.MAGENTA, Fore.WHITE
BR,DM,RS = Style.BRIGHT, Style.DIM, Style.RESET_ALL
SPONSOR_KANAL = "https://t.me/darkkanal7"
SPONSOR_ADMIN = "@zarkaCPT"

GITHUB_USER = "knk27779-arch"
GITHUB_REPO = "X-Veri"
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN", "")

def temizle(): os.system("cls" if os.name=="nt" else "clear")

def sayac_oku_ve_arttir():
    import base64
    def guncelle(dosya):
        raw = f"https://raw.githubusercontent.com/{GITHUB_USER}/{GITHUB_REPO}/main/{dosya}"
        api = f"https://api.github.com/repos/{GITHUB_USER}/{GITHUB_REPO}/contents/{dosya}"
        mevcut = 0; sha = None
        try:
            r = requests.get(raw, timeout=5)
            if r.status_code == 200: mevcut = int(r.text.strip())
        except: pass
        yeni = mevcut + 1
        try:
            if GITHUB_TOKEN:
                h = {"Authorization": f"token {GITHUB_TOKEN}", "Accept": "application/vnd.github+json"}
                r2 = requests.get(api, headers=h, timeout=5)
                if r2.status_code == 200: sha = r2.json().get("sha")
                payload = {"message": "Sayac +1", "content": base64.b64encode(str(yeni).encode()).decode()}
                if sha: payload["sha"] = sha
                requests.put(api, headers=h, json=payload, timeout=5)
        except: pass
        return yeni
    return guncelle("sayac.txt"), guncelle("sayac_giris.txt")

def vpn_kontrol():
    print(M+BR+"[*] VPN kontrol ediliyor...")
    try:
        r = requests.get("http://ip-api.com/json/?fields=status,proxy,hosting,query", timeout=5).json()
        ip = r.get("query","?")
        if not (r.get("proxy") or r.get("hosting")):
            print(R+BR+"[!] UYARI: VPN KAPALI! Guvenlik icin VPN acmaniz onerilir. Devam ediliyor...")
            print(Y+BR+f"[*] IP: {ip}\n"); time.sleep(2)
        else:
            print(G+BR+f"[✓] VPN aktif. IP: {ip}\n")
    except: print(Y+BR+"[!] VPN kontrol edilemedi, devam ediliyor...\n")

def reklam_kisa():
    print(M+BR+"[Sponsor] "+C+BR+SPONSOR_KANAL+M+BR+" | "+C+BR+SPONSOR_ADMIN)

def reklam_goster():
    print(M+BR+"╔══ SPONSOR ══╗")
    print(M+BR+"║ "+Y+BR+f"{SPONSOR_KANAL:<33}"+M+BR+"║")
    print(M+BR+"║ "+Y+BR+f"{SPONSOR_ADMIN:<33}"+M+BR+"║")
    print(M+BR+"╚══════════════╝")

LOGO = r"""
██╗  ██╗   ██╗   ██╗███████╗██████╗ ██╗
╚██╗██╔╝   ╚██╗ ██╔╝██╔════╝██╔══██╗██║
 ╚███╔╝     ╚████╔╝ █████╗  ██████╔╝██║
 ██╔██╗      ╚██╔╝  ██╔══╝  ██╔══██╗██║
██╔╝ ██╗      ██║   ███████╗██║  ██║██║
╚═╝  ╚═╝      ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝
"""
def buyuk_logo():
    for i, line in enumerate(LOGO.strip("\n").split("\n")):
        print([R,Y,G,C,B,M][i%6]+BR+line)
    print()

UAS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0",
    "Mozilla/5.0 (Linux; Android 13; Pixel 7) Chrome/120.0.0.0 Mobile",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_1 like Mac OS X) Mobile/15E148"
]
def ua_headers(ua="random"):
    return {"User-Agent": random.choice(UAS) if ua=="random" else ua}

def ua_sec():
    print(C+BR+"\n[0] Rastgele")
    for i,u in enumerate(UAS,1): print(Y+BR+f"[{i}] "+W+u[:55])
    s=input(Y+BR+"Secim > "+W).strip()
    if s in ("0",""): return "random"
    try:
        i=int(s)-1
        if 0<=i<len(UAS): return UAS[i]
    except: pass
    return "random"

def ddos_load_test(url, toplam=100, es_zamanli=10):
    print(Y+BR+f"\n[*] DDoS / Yuk Testi: {url}")
    print(C+BR+f"[*] Toplam istek: {toplam} | Es zamanli: {es_zamanli}")
    print(R+BR+"[!] Sadece kendi sitenizde veya izinli hedefte kullanin!\n")
    sonuclar=[]; kilit=threading.Lock()
    def isci():
        for _ in range(toplam//es_zamanli):
            t0=time.time()
            try:
                r=requests.get(url, headers=ua_headers(), timeout=8)
                with kilit: sonuclar.append((r.status_code, time.time()-t0))
            except Exception:
                with kilit: sonuclar.append((0, time.time()-t0))
    th=[threading.Thread(target=isci) for _ in range(es_zamanli)]
    bas=time.time()
    for t in th: t.start()
    for t in th: t.join()
    sure=time.time()-bas
    if not sonuclar: print(R+BR+"[!] Hic istek tamamlanamadi."); return
    basarili=[s for s in sonuclar if 200<=s[0]<400]
    hatali=[s for s in sonuclar if s[0]==0 or s[0]>=400]
    sureler=[s[1] for s in sonuclar if s[0]!=0]
    print(G+BR+f"\n[✓] Tamamlandi: {len(sonuclar)} istek ({sure:.2f} sn)")
    print(W+BR+f"    Basarili: {len(basarili)} | Hatali: {len(hatali)}")
    if sureler:
        print(W+BR+f"    Min: {min(sureler):.3f}s | Ortalama: {sum(sureler)/len(sureler):.3f}s | Max: {max(sureler):.3f}s")
        print(W+BR+f"    Istek/sn (RPS): {len(sonuclar)/sure:.2f}")
    dagilim={}
    for s,_ in sonuclar: dagilim[s]=dagilim.get(s,0)+1
    print(C+BR+"\n[📊 HTTP Durum Dagilimi]")
    for kod,adet in sorted(dagilim.items()):
        renk=G if 200<=kod<400 else R
        print(W+BR+f"    {kod}: "+renk+str(adet))
    reklam_kisa()

PAYLOADS = ["'", "\"", "' OR '1'='1", "' OR 1=1--", "1' AND SLEEP(5)--"]
ERRORS = ["sql syntax","unclosed quotation","sqlstate","mysql_fetch","syntax error"]
def sqli_tara(url, ua="random"):
    print(Y+BR+f"[*] Taranıyor: {url}")
    p = urlparse(url); q = parse_qs(p.query)
    if not q: print(R+BR+"[!] Parametre yok."); return
    for param in q:
        for pl in PAYLOADS:
            tp = {k:v[0] for k,v in q.items()}; tp[param]=pl
            tu = f"{p.scheme}://{p.netloc}{p.path}?{urlencode(tp)}"
            try:
                r = requests.get(tu, timeout=8, headers=ua_headers(ua))
                for e in ERRORS:
                    if e in r.text.lower():
                        print(G+BR+f"[✓] SQLi BULUNDU: {param}={pl}"); return True
            except: continue
    print(R+BR+"[!] Acik bulunamadi."); return False

LOG_FILE="xveri_visitors.log"
HTML_PAGE="<h1 style='color:#f0f'>X - V E R I</h1><p>Kayit alindi.</p>"
app=Flask(__name__)
@app.route("/")
def index():
    ip=(request.headers.get("X-Forwarded-For",request.remote_addr) or "?").split(",")[0].strip()
    with open(LOG_FILE,"a",encoding="utf-8") as f: f.write(json.dumps({"time":str(datetime.datetime.now()),"ip":ip})+"\n")
    print(G+BR+f"[+] Ziyaretci: {ip}")
    return render_template_string(HTML_PAGE)

def ip_logger_baslat():
    print(G+BR+"[*] IP Logger -> http://0.0.0.0:5000")
    try: app.run(host="0.0.0.0",port=5000,debug=False,use_reloader=False)
    except KeyboardInterrupt: pass

def scraper(url, ua="random"):
    try:
        r=requests.get(url,headers=ua_headers(ua),timeout=10)
        soup=BeautifulSoup(r.text,"html.parser")
        print(G+BR+f"[✓] Baslik: {soup.title.string if soup.title else '(yok)'}")
        for a in soup.find_all("a",href=True)[:10]:
            print(W+f"  {a.get_text(strip=True)[:30]} -> "+C+a["href"][:60])
    except Exception as e: print(R+BR+f"[!] Hata: {e}")

def scraper_kaydet(url, ua="random"):
    fname=f"scrape_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    try:
        r=requests.get(url,headers=ua_headers(ua),timeout=10)
        soup=BeautifulSoup(r.text,"html.parser")
        open(fname,"w",encoding="utf-8").write(soup.get_text("\n",strip=True))
        print(G+BR+f"[✓] Kaydedildi: {fname}")
    except Exception as e: print(R+BR+f"[!] Hata: {e}")

def crawler(start, maxp=20, ua="random"):
    base=urlparse(start).netloc; vis=set(); q=deque([start]); found=[]
    while q and len(vis)<maxp:
        u=q.popleft()
        if u in vis: continue
        vis.add(u)
        try:
            r=requests.get(u,headers=ua_headers(ua),timeout=8)
            if r.status_code!=200: continue
            found.append(u); print(G+BR+f"  [{len(vis):03d}] {u[:75]}")
            soup=BeautifulSoup(r.text,"html.parser")
            for a in soup.find_all("a",href=True):
                l=urljoin(u,a["href"]).split("#")[0]
                if urlparse(l).netloc==base and l not in vis and l not in q: q.append(l)
        except: continue
    print(G+BR+f"[✓] Bitti. {len(found)} sayfa.")

def site_duzenle(url, ua="random"):
    try:
        r=requests.get(url,headers=ua_headers(ua),timeout=10)
        soup=BeautifulSoup(r.text,"html.parser")
        forms=soup.find_all("form")
        if not forms: print(R+BR+"[!] Form yok."); return
        for i,f in enumerate(forms): print(Y+BR+f"[{i+1}] {f.get('method','GET').upper()} {urljoin(url,f.get('action',url))}")
        idx=int(input("Form no > ").strip() or "1")-1
        f=forms[idx]; act=urljoin(url,f.get("action",url)); met=(f.get("method") or "GET").upper()
        data={}
        for inp in f.find_all(["input","textarea","select"]):
            n=inp.get("name")
            if n:
                v=input(f"  {n} > ").strip()
                if v: data[n]=v
        resp=requests.post(act,data=data,headers=ua_headers(ua),timeout=10) if met=="POST" else requests.get(act,params=data,headers=ua_headers(ua),timeout=10)
        print(G+BR+f"[✓] HTTP {resp.status_code}")
    except Exception as e: print(R+BR+f"[!] Hata: {e}")

def yerel_db_wipe(db):
    if not os.path.exists(db): print(R+BR+"[!] Dosya yok."); return
    conn=None
    try:
        conn=sqlite3.connect(db); cur=conn.cursor()
        cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
        ts=[r[0] for r in cur.fetchall()]
        for i,t in enumerate(ts,1):
            cur.execute(f"SELECT COUNT(*) FROM {t}")
            print(W+f"  [{i}] {t} ({cur.fetchone()[0]} kayit)")
        sec=input("Silinecek no > ").strip()
        if sec:
            t=ts[int(sec)-1]
            if input(f"'{t}' DROP? [e/H] > ").lower()=="e":
                cur.execute(f"DROP TABLE {t}"); conn.commit(); print(G+BR+"[✓] Silindi.")
    except Exception as e: print(R+BR+f"[!] Hata: {e}")
    finally:
        if conn: conn.close()

def wifi_audit():
    try:
        out=subprocess.check_output(["termux-wifi-connectioninfo"],stderr=subprocess.DEVNULL,timeout=5).decode()
        info=json.loads(out)
        print(C+BR+f"[*] SSID: {info.get('ssid')} | IP: {info.get('ip')}")
    except: print(DM+"(termux-api yok)")
    try:
        ip=socket.gethostbyname(socket.gethostname()); base=ip.rsplit(".",1)[0]
        print(C+BR+f"[*] Tarama {base}.1-254")
        found=[]
        for i in range(1,255):
            x=f"{base}.{i}"; s=socket.socket(); s.settimeout(0.05)
            if s.connect_ex((x,80))==0: found.append(x); print(G+BR+f"  [✓] {x}")
            s.close()
        print(C+BR+f"[*] Toplam: {len(found)}")
    except Exception as e: print(R+BR+f"[!] Hata: {e}")

def loglari_goster():
    if not os.path.exists(LOG_FILE): print(R+BR+"[!] Kayit yok."); return
    for i,l in enumerate(open(LOG_FILE,encoding="utf-8"),1):
        try: d=json.loads(l); print(W+f"  [{i}] "+Y+d["time"]+C+f"  {d['ip']}")
        except: pass

def loglari_temizle():
    if os.path.exists(LOG_FILE): open(LOG_FILE,"w").close(); print(G+BR+"[✓] Temizlendi.")

def menu(ua, s1, s2):
    temizle(); buyuk_logo()
    print(C+BR+" ══ X-VERI ══")
    print(G+BR+f"  [SAYAC 1] Tool Calistirma: {s1} kisi")
    print(G+BR+f"  [SAYAC 2] GitHub Giris: {s2} kisi")
    print(G+BR+f"  [VPN] UA: {ua if ua!='random' else 'RASTGELE'}")
    print(); reklam_goster()
    for n,t in [
        ("1","SQL Injection Tara"),("2","IP Logger Baslat"),("3","Web Scraper"),
        ("4","Web Scraper + Kaydet"),("5","Web Crawler"),("6","SITE DUZENLE"),
        ("7","YEREL DB TEST"),("8","Wi-Fi DENETIM"),("9","Loglari Goruntule"),
        ("10","Loglari Temizle"),("11","User-Agent Degistir"),
        ("12","DDOS / YUK TESTI (Load Test)")
    ]:
        print(G+BR+f"  [{n}] "+W+t)
    print(R+BR+"  [0] Cikis")
    return input(Y+BR+"\n  Secim > "+W).strip()

def main():
    temizle(); buyuk_logo(); reklam_goster(); vpn_kontrol()
    s1, s2 = sayac_oku_ve_arttir()
    ua="random"
    while True:
        s=menu(ua,s1,s2)
        if s=="1": url=input("URL > ").strip(); sqli_tara(url,ua); input("Enter...")
        elif s=="2": ip_logger_baslat()
        elif s=="3": url=input("URL > ").strip(); scraper(url,ua); input("Enter...")
        elif s=="4": url=input("URL > ").strip(); scraper_kaydet(url,ua); input("Enter...")
        elif s=="5":
            url=input("URL > ").strip()
            try: mp=int(input("Max sayfa [20] > ") or "20")
            except: mp=20
            crawler(url,mp,ua); input("Enter...")
        elif s=="6": url=input("URL > ").strip(); site_duzenle(url,ua); input("Enter...")
        elif s=="7": db=input("SQLite dosya > ").strip(); yerel_db_wipe(db); input("Enter...")
        elif s=="8": wifi_audit(); input("Enter...")
        elif s=="9": loglari_goster(); input("Enter...")
        elif s=="10": loglari_temizle(); input("Enter...")
        elif s=="11": ua=ua_sec(); input("Enter...")
        elif s=="12":
            url=input("Hedef URL (kendi siten/izinli) > ").strip()
            try:
                toplam=int(input("Toplam istek [100] > ") or "100")
                es=int(input("Es zamanli [10] > ") or "10")
                if toplam>1000: toplam=1000
                if es>50: es=50
                ddos_load_test(url, toplam, es)
            except ValueError: print(R+BR+"[!] Gecersiz sayi.")
            input("Enter...")
        elif s=="0": sys.exit(0)

if __name__=="__main__":
    try: main()
    except KeyboardInterrupt: sys.exit(0)
