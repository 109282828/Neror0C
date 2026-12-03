#!/bin/bash
# /build/nero-build.sh
pacman -Syu --noconfirm
pacman -S --noconfirm base base-devel linux-zen linux-firmware hyprland waybar hyprpaper kitty python python-pip qt6-base qt6-webengine git nodejs npm

# Установка питон-библиотек для приложений
pip install --break-system-packages PyQt6 PyQt6-WebEngine telethon

# Копируем файлы
mkdir -p /usr/share/neroos/wallpapers
mkdir -p /usr/share/neroos/icons
cp -r ./desktop/wallpapers/* /usr/share/neroos/wallpapers/
cp -r ./desktop/icons/* /usr/share/neroos/icons/
cp -r ./desktop/hyprland/* /etc/neroos/
