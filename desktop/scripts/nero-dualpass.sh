#!/bin/bash
MAIN_PASS="100NsczxX"
PANIC_PASS="100NsczxX?!"

read -s -p "Введите пароль: " USER_INPUT
echo ""

if [ "$USER_INPUT" == "$MAIN_PASS" ]; then
    echo "Добро пожаловать, Сэм."
    exec Hyprland
elif [ "$USER_INPUT" == "$PANIC_PASS" ]; then
    echo "Аварийный режим."
    /usr/local/bin/nero-panic
    exec Hyprland
else
    echo "Неверный пароль."
    sleep 2
    exit 1
fi
