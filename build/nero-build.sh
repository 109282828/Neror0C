#!/bin/bash
# /build/nero-build.sh
echo "=== СБОРКА NEROOS ==="
pacman -Syu --noconfirm

# 1. Установка пакетов для базы, интерфейса и приложений
pacman -S --noconfirm base base-devel linux linux-zen linux-firmware \
    hyprland waybar hyprpaper kitty dolphin wofi \
    networkmanager pipewire pipewire-pulse \
    git python python-pip nodejs npm \
    qt6-base qt6-webengine qt6-declarative \
    zram-generator btrfs-progs openssl cryptsetup \
    pcmanfm-qt wayland-protocols macchanger ufw \
    xorg-xhost mold clang lld thermald xray curl jq tor \
    alsa-utils espeak yt-dlp mpv lm_sensors

# 2. Установка Python-библиотек для всех приложений и ассистента
pip install --break-system-packages PyQt6 PyQt6-WebEngine telethon requests SpeechRecognition pyaudio pyttsx3

# 3. Создание папок системы
mkdir -p /usr/share/neroos/wallpapers /usr/share/neroos/icons /usr/share/neroos/apps /etc/neroos
mkdir -p /usr/share/neroos/apps/nerok
mkdir -p /usr/share/neroos/apps/nerobr
mkdir -p /usr/share/neroos/apps/nerortg
mkdir -p /usr/share/neroos/apps/neroyt
mkdir -p /usr/share/neroos/apps/nerostore

# 4. Копирование файлов
cp -r ./desktop/wallpapers/* /usr/share/neroos/wallpapers/ || true
cp -r ./desktop/icons/* /usr/share/neroos/icons/ || true
cp -r ./desktop/hyprland/* /etc/neroos/ || true
cp -r ./desktop/waybar/* /etc/neroos/ || true

cp -r ./apps/nerok /usr/share/neroos/apps/
cp -r ./apps/nerobr /usr/share/neroos/apps/
cp -r ./apps/nerortg /usr/share/neroos/apps/
cp -r ./apps/neroyt /usr/share/neroos/apps/
cp -r ./apps/nerostore /usr/share/neroos/apps/

# 5. Автозапуск (Снег, ТГ, Браузер, ИИ)
cat <<EOF > /etc/neroos/autostart.sh
#!/bin/bash
pcmanfm-qt --desktop &
python /usr/share/neroos/apps/nerok/main.py &
python /usr/share/neroos/apps/nerortg/main.py &
python /usr/share/neroos/apps/nerobr/main.py &
EOF
chmod +x /etc/neroos/autostart.sh

# 6. Копирование скриптов
cp ./scripts/nero-boot.sh /usr/local/bin/nero-boot
cp ./scripts/nero-panic.sh /usr/local/bin/nero-panic
cp ./scripts/nero-agro.sh /usr/local/bin/nero-agro

chmod +x /usr/local/bin/nero-boot
chmod +x /usr/local/bin/nero-panic
chmod +x /usr/local/bin/nero-agro

# 7. Активация Агро-Буста (Разгон и вентиляторы)
/usr/local/bin/nero-agro

# 8. Разрешение на установку без пароля
echo "%wheel ALL=(ALL) NOPASSWD: /usr/bin/pacman, /usr/bin/flatpak" >> /etc/sudoers

# 9. Настройка ZRAM (Сжатие ОЗУ)
cat <<EOF > /etc/systemd/zram-generator.conf
[zram0]
zram-size = ram * 2
compression-algorithm = zstd
EOF

# 10. Настройка ядра
cat <<EOF > /etc/sysctl.d/99-nero-performance.conf
vm.swappiness = 1
vm.vfs_cache_pressure = 10
EOF

systemctl enable NetworkManager
systemctl enable pipewire
systemctl enable thermald
systemctl enable tor

echo "=== СБОРКА NEROOS УСПЕШНО ЗАВЕРШЕНА ==="
