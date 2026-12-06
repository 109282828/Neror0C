#!/bin/bash
# 1. Процессор на максимум
echo performance | tee /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 2>/dev/null
# 2. Отключаем энергосбережение
echo 0 | tee /sys/devices/system/cpu/cpu*/cpufreq/boost 2>/dev/null
# 3. Очистка оперативной памяти
sync; echo 3 > /proc/sys/vm/drop_caches
# 4. Сеть (BBR) и минимум swap
sysctl -w net.core.default_qdisc=fq
sysctl -w net.ipv4.tcp_congestion_control=bbr
sysctl -w vm.swappiness=1
sysctl -w vm.vfs_cache_pressure=50
# 5. Вентиляторы (если поддерживается)
HWMon=$(find /sys/devices/platform/acer-wmi/hwmon -name pwm1_enable 2>/dev/null)
if [ -n "$HWMon" ]; then echo "1" > "$HWMon"; fi
