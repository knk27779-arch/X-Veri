import os, sys, json, time, random, string, socket, sqlite3, datetime, subprocess, threading
from urllib.parse import urlparse, parse_qs, urlencode, urljoin
from collections import deque
try:
    import requests
    from colorama import init, Fore, Style
    from flask import Flask, request, render_template_string
    from bs4 import BeautifulSoup
except ImportError:
    os.system("pip install requests colorama flask beautifulsoup4 -q")
    sys.exit(0)
init(autoreset=True)
R,G,Y,B,C,M,W=Fore.RED,Fore.GREEN,Fore.YELLOW,Fore.BLUE,Fore.CYAN,Fore.MAGENTA,Fore.WHITE
BR,RS=Style.BRIGHT,Style.RESET_ALL
_KEY_DOSYA=os.path.join(os.path.dirname(os.path.abspath(__file__)),"keys.json")
_ADMIN_KEY='admin"or"9'
_KEYS={}; _BAS=0.0; _KEY=None; _AKT=False
def _yukle():
    if os.path.exists(_KEY_DOSYA):
        try:
            with open(_KEY_DOSYA,"r",encoding="utf-8") as f: return json.load(f)
        except: return {}
    return {}
def _kaydet(d):
    try:
        with open(_KEY_DOSYA,"w",encoding="utf-8") as f: json.dump(d,f,ensure_ascii=False,indent=2)
    except: pass
def _fmt(sn):
    sn=int(max(0,sn)); s=sn%60; d=(sn//60)%60; sa=(sn//3600)%24; g=sn//86400
    return f"{g}g {sa:02d}:{d:02d}:{s:02d}" if g else (f"{sa:02d}:{d:02d}:{s:02d}" if sa else f"{d:02d}:{s:02d}")
def _uret(sn,tip):
    global _KEYS
    p=[''.join(random.choices(string.ascii_uppercase+string.digits,k=4)) for _ in range(3)]
    k=f"XV-{p[0]}-{p[1]}-{p[2]}"
    _KEYS[k]={"sure":sn,"tip":tip}; _kaydet(_KEYS); return k
def _sayac():
    global _AKT
    while True:
        if _AKT and _KEY and _KEY in _KEYS:
            if _BAS+_KEYS[_KEY]["sure"]-time.time()<=0:
                print("\n"+R+BR+"[SURE DOLDU]"+RS); os._exit(1)
        time.sleep(1)
def temizle(): os.system("cls" if os.name=="nt" else "clear")
def _admin():
    global _KEYS
    while True:
        temizle()
        print(M+BR+"=== X-VERI ADMIN KEY URETICI ==="+RS)
        print(G+BR+"  [1] "+W+"10 DK Key")
        print(G+BR+"  [2] "+W+"1 Gunluk Key")
        print(G+BR+"  [3] "+W+"1 Aylik Key")
        print(G+BR+"  [4] "+W+"Ozel Sure")
        print(G+BR+"  [5] "+W+"Listele")
        print(G+BR+"  [6] "+W+"Sil")
        print(R+BR+"  [0] "+W+"Araclara Gec")
        s=input(Y+BR+"\n  Secim > "+W).strip()
        if s=="1": print(G+BR+"[Key]: "+_uret(600,"10 DK")); input("Enter...")
        elif s=="2": print(G+BR+"[Key]: "+_uret(86400,"1 GUN")); input("Enter...")
        elif s=="3": print(G+BR+"[Key]: "+_uret(2592000,"1 AY")); input("Enter...")
        elif s=="4":
            try: dk=int(input("Kac dk? > ")); print(G+BR+"[Key]: "+_uret(dk*60,f"{dk} DK"))
            except: pass
            input("Enter...")
        elif s=="5":
            for k,v in _KEYS.items(): print(Y+k+" "+G+v["tip"])
            input("Enter...")
        elif s=="6":
            k=input("Key > ").strip()
            if k in _KEYS: del _KEYS[k]; _kaydet(_KEYS)
            input("Enter...")
        elif s=="0": return
