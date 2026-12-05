#!/bin/bash
chosen=$(echo -e "Настройки\nПриложения\nВыключить\nПерезагрузить\nВыйти" | wofi --dmenu --prompt "Меню" --location center --width 300)

case "$chosen" in
    "Настройки") nm-connection-editor ;;
    "Приложения") wofi --show drun ;;
    "Выключить") systemctl poweroff ;;
    "Перезагрузить") systemctl reboot ;;
    "Выйти") hyprctl dispatch exit ;;
esac
