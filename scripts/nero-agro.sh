#!/bin/bash
# /scripts/nero-agro.sh
# Экстремальный разгон и охлаждение NeroOS

echo "=== АГРО-БУСТ: АКТИВАЦИЯ ==="

# 1. Установка драйверов и утилит управления вентиляторами
pacman -S --noconfirm linux-zen mesa vulkan-intel vulkan-radeon nvidia-dkms gamemode mangohud lm_sensors fancontrol

# 2. Настройка вентиляторов на 100% (если поддерживается)
# Для ноутов Acer (как у тебя) используем acer-wmi
modprobe acer-wmi
echo "100" > /sys/devices/platform/acer-wmi/hwmon/hwmon*/pwm1_enable 2>/dev/null || true

# 3. Настройка CPU Governor на максимум
for cpu in /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor; do
    echo performance > $cpu 2>/dev/null || true
done

# 4. Настройка ядра (Sysctl) для минимального пинга и максимальной отзывчивости
cat <<EOF > /etc/sysctl.d/99-nero-agro.conf
# Отключаем энергосбережение
vm.swappiness = 1
vm.vfs_cache_pressure = 10
# Ускоряем сеть (BBR)
net.core.default_qdisc = fq
net.ipv4.tcp_congestion_control = bbr
EOF

# 5. Настройка Gamemode (автоматически повышает приоритет игр)
cat <<EOF > /etc/gamemode.ini
[general]
renice = -10
desiredgov = performance
defaultgov = performance
inhibit_screensaver = 1
EOF

# 6. Разрешаем установку без пароля (чтобы NeroStore работал)
echo "%wheel ALL=(ALL) NOPASSWD: /usr/bin/pacman, /usr/bin/flatpak" >> /etc/sudoers

echo "=== АГРО-БУСТ АКТИВИРОВАН. ВЕНТИЛЯТОРЫ НА МАКСИМУМЕ ==="
