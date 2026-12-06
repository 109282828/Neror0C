#!/bin/bash
tor_status=$(systemctl is-active tor)
xray_status=$(pgrep -x xray > /dev/null && echo "active" || echo "inactive")
echo "Tor: $tor_status | Xray: $xray_status"
