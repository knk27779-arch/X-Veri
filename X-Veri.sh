#!/data/data/com.termux/files/usr/bin/bash
clear
printf '\033[95m╔══════════════════════════════════╗\033[0m\n'
printf '\033[95m║          X - V E R I             ║\033[0m\n'
printf '\033[95m╚══════════════════════════════════╝\033[0m\n'

python -c "import requests, colorama, flask, bs4" 2>/dev/null
if [ $? -ne 0 ]; then
    printf '\033[96m[*] Moduller kuruluyor...\033[0m\n'
    pip install requests colorama flask beautifulsoup4 -q
fi

python X-Veri.py
