#!/bin/bash

# Ждем загрузки сети
sleep 10

while true; do
    # Проверяем, пингуется ли 1.1.1.1 (интернет есть?)
    if ! ping -c 1 -W 2 1.1.1.1 > /dev/null 2>&1; then
        # Если пинга нет (инет пропал), убиваем Tor и Xray
        pkill -9 tor
        pkill -9 xray
        # Блокируем весь трафик кроме локального (опционально)
        # iptables -P OUTPUT DROP
    else
        # Если инет есть, проверяем, запущен ли Tor. Если нет — запускаем.
        if ! pgrep -x "tor" > /dev/null; then
            systemctl start tor
        fi
        # Проверяем Xray
        if ! pgrep -x "xray" > /dev/null; then
            nohup xray run -c ~/.config/xray/config.json >/dev/null 2>&1 &
        fi
    fi
    sleep 5
done
