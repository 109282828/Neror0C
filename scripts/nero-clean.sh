#!/bin/bash
# /scripts/nero-clean.sh
# Стирание логов и мусора

echo "=== ОЧИСТКА СЛЕДОВ ==="

# 1. Очистка системных логов
rm -rf /var/log/*
journalctl --vacuum-time=1s

# 2. Очистка истории bash
cat /dev/null > ~/.bash_history

# 3. Очистка кэша приложений
rm -rf ~/.cache/*
rm -rf /tmp/*
rm -rf /var/tmp/*

# 4. Очистка истории браузера (если используется)
rm -rf ~/.config/nerobr/History
rm -rf ~/.config/nerobr/Cookies

# 5. Удаление временных файлов Xray/Tor
rm -rf /tmp/.X11-unix/*
rm -rf /var/lib/tor/*

# 6. Очистка swap (если используется)
swapoff -a && swapon -a

echo "=== СЛЕДЫ СТЕРТЫ ==="
