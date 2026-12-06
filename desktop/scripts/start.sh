#!/bin/bash
sleep 2
swaybg -i /usr/share/neroos/wallpapers/wall.jpg -m fill &
waybar &
systemctl start tor
nohup xray run -c /home/sam/.config/xray/config.json >/dev/null 2>&1 &
