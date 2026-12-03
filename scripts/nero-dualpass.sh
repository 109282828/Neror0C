#!/bin/bash
# /scripts/nero-dualpass.sh
# Перехват пароля при входе

# Основной и аварийный пароли
MAIN_PASS="100NsczxX"
PANIC_PASS="100NsczxX?!"

# Запрашиваем пароль без вывода на экран
read -s -p "Введите пароль: " USER_INPUT
echo ""

if [ "$USER_INPUT" == "$MAIN_PASS" ]; then
    echo "Добро пожаловать, Сэм. Загружаю NeroOS..."
    # Запуск обычного интерфейса
    exec start-hyprland
    
elif [ "$USER_INPUT" == "$PANIC_PASS" ]; then
    echo "Аварийный режим активирован. Скрываю данные..."
    # Вызов скрипта паники (прячет файлы и приложения)
    /usr/local/bin/nero-panic
    # Запуск "пустого" интерфейса (только Мой компьютер и Корзина)
    exec start-hyprland-empty
    
else
    echo "Неверный пароль. Доступ запрещен."
    sleep 2
    exit 1
fi
