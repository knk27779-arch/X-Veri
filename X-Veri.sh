#!/data/data/com.termux/files/usr/bin/bash
clear
echo -e "\033[95m╔══════════════════════════════════╗\033[0m"
echo -e "\033[95m║          X - V E R I             ║\033[0m"
echo -e "\033[95m╚══════════════════════════════════╝\033[0m"

python -c "import requests, colorama, flask, bs4" 2>/dev/null
if [ $? -ne 0 ]; then
    echo -e "\033[96m[*] Moduller kuruluyor...\033[0m"
    pip install requests colorama flask beautifulsoup4 -q
fi

python X-Veri.py
