#!/bin/bash
# Скрипт для вывода статуса в yad
while true; do
    # Получаем данные
    CPU=$(top -bn1 | grep "Cpu(s)" | sed "s/.*, *\([0-9.]*\)%* id.*/\1/" | awk '{print 100 - $1}')
    RAM=$(free | grep Mem | awk '{print $3/$2 * 100.0}')
    TOR=$(systemctl is-active tor)
    XRAY=$(pgrep -x xray > /dev/null && echo "active" || echo "inactive")
    IP=$(curl -s --socks5 127.0.0.1:1081 https://ifconfig.me || echo "Offline")
    
    # Выводим текст
    echo "SYSTEM: CPU ${CPU}% | RAM ${RAM}%"
    echo "ANON: Tor ${TOR} | Xray ${XRAY}"
    echo "IP: ${IP}"
    
    # Пауза перед обновлением
    sleep 2
done
