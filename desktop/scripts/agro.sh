#!/bin/bash
# CPU на максимум
echo performance | tee /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 2>/dev/null
# Очистка памяти
sync; echo 3 > /proc/sys/vm/drop_caches
# Сеть BBR
sysctl -w net.core.default_qdisc=fq
sysctl -w net.ipv4.tcp_congestion_control=bbr
# Swap в минимум
sysctl -w vm.swappiness=1
# Вентиляторы (если поддерживается)
HWMon=$(find /sys/devices/platform/acer-wmi/hwmon -name pwm1_enable 2>/dev/null)
if [ -n "$HWMon" ]; then echo "1" > "$HWMon"; fi
