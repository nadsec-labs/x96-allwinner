# System inventory & qualification

[Project home](../../README.md) · [Documentation index](../README.md)

## Getting Started

The existing Armbian environment is the starting point.

No additional flash is required for initial qualification.

### System collection

```bash
sh scripts/collect-linux.sh
```

### Create a local evidence directory

```bash
mkdir -p evidence
```

### Kernel and distribution

```bash
uname -a
cat /etc/armbian-release
cat /proc/cpuinfo
free -h
lsblk
lsusb
lsmod
```

### Boot configuration

```bash
cat /boot/armbianEnv.txt 2>/dev/null

findmnt /
```

### Device Tree identification

```bash
tr '\0' '\n' \
    < /sys/firmware/devicetree/base/compatible

cat /sys/firmware/devicetree/base/model
```

### GPIO enumeration

```bash
gpiodetect
gpioinfo
```

### Thermal monitoring

```bash
sh scripts/sample-thermal.sh 300 \
    > evidence/thermal-idle.csv
```

### CPU frequency

```bash
for policy in /sys/devices/system/cpu/cpufreq/policy*; do
    echo "$policy"
    cat "$policy/scaling_cur_freq"
    cat "$policy/scaling_available_frequencies" 2>/dev/null
done
```

### Graphics and multimedia

```bash
ls -l /dev/dri
glxinfo -B
eglinfo
v4l2-ctl --list-devices
media-ctl -p
```

### Regulator inventory

```bash
ls /sys/class/regulator/
```

Some commands require optional packages, debugging interfaces or elevated privileges.

The current collectors require physical target validation.

---

## Research Toolchain

| Tool | Purpose |
|---|---|
| Readelf | ELF inspection |
| Sunxi Tools | SoC identification / FEL |
| U-Boot | Bootloader engineering |
| DTC | Device Tree analysis |
| libgpiod | GPIO enumeration |
| Bus Pirate | Hardware interfaces |
| Logic analyzer | Digital signal acquisition |
| Oscilloscope | Electrical signal analysis |
| FFmpeg | Multimedia testing |
| GStreamer | Multimedia pipelines |
| V4L2 Utils | Video subsystem |
| Mesa Utils | GPU qualification |
| Memtester | DRAM stability |
| Stress-ng | Controlled workloads |
| Fio | Storage testing |
| Iperf3 | Network testing |
| Perf | Performance analysis |
| Ftrace | Kernel tracing |
| OpenSSL | Crypto qualification |

The toolchain is selected according to each research track rather than installed indiscriminately. Ghidra, JADX, APKTool, Binwalk, ADB, Wireshark, Zeek and YARA are documented in the cyber branch.

---
