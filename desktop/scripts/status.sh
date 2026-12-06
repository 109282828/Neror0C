#!/bin/bash
TOR=$(systemctl is-active tor)
XRAY=$(pgrep -x xray > /dev/null && echo "active" || echo "inactive")
IP=$(curl -s --socks5 127.0.0.1:1081 https://ifconfig.me || echo "Offline")
echo "================================"
echo "     ANONYMITY STATUS"
echo "================================"
echo " Tor:  $TOR"
echo " Xray: $XRAY"
echo " IP:   $IP"
echo " Proxy change: every 30 min"
echo "================================"
