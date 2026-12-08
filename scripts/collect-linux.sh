#!/bin/sh
# Read-only inventory for an authorized Linux lab device. Run with sh.
set -eu
umask 077
out=$(mktemp -d "${TMPDIR:-/tmp}/x96-inventory.XXXXXX")
capture() { name=$1; shift; "$@" > "$out/$name.txt" 2>&1 || :; }
optional() { name=$1; shift; if command -v "$1" >/dev/null 2>&1; then capture "$name" "$@"; fi; }
capture date date -u
capture kernel uname -a
capture cpu cat /proc/cpuinfo
capture memory cat /proc/meminfo
optional lscpu lscpu
optional block lsblk -o NAME,TYPE,SIZE,RO,FSTYPE,MODEL
capture modules cat /proc/modules
capture dmesg dmesg
optional usb lsusb
optional gpu glxinfo -B
optional egl eglinfo
optional v4l2 v4l2-ctl --list-devices
optional audio aplay -l
if [ -r /proc/config.gz ]; then optional kernel-config zcat /proc/config.gz; fi
if [ -r "/boot/config-$(uname -r)" ]; then capture boot-config cat "/boot/config-$(uname -r)"; fi
for base in /sys/firmware/devicetree/base /proc/device-tree; do
  [ -d "$base" ] || continue
  for f in model compatible; do
    [ -r "$base/$f" ] && tr "\000" "\n" < "$base/$f" > "$out/dt-$f.txt" || :
  done
  optional device-tree dtc -I fs -O dts "$base"
  break
done
{
  for d in /sys/class/thermal/thermal_zone* /sys/class/thermal/cooling_device* /sys/devices/system/cpu/cpufreq/policy* /sys/class/devfreq/* /sys/class/regulator/regulator.*; do
    [ -d "$d" ] || continue
    for f in type temp cur_state max_state scaling_driver scaling_governor scaling_cur_freq scaling_min_freq scaling_max_freq cpuinfo_max_freq scaling_available_frequencies cur_freq available_frequencies name microvolts state trip_point_*_temp trip_point_*_type; do
      for p in "$d"/$f; do
        [ -f "$p" ] && [ -r "$p" ] || continue
        printf "%s: " "$p"; cat "$p" 2>/dev/null || :
      done
    done
  done
} > "$out/sysfs.txt"
{
  for d in /sys/bus/i2c/devices/* /sys/bus/platform/devices/* /sys/class/drm/card* /sys/class/video4linux/video*; do
    [ -d "$d" ] || continue
    printf "%s " "$d"; readlink "$d/driver" 2>/dev/null || printf "\n"
    [ ! -r "$d/name" ] || cat "$d/name"
  done
} > "$out/drivers.txt"
if command -v v4l2-ctl >/dev/null 2>&1; then
  for dev in /dev/video*; do
    [ -c "$dev" ] || continue
    capture "$(basename "$dev")-formats" v4l2-ctl -d "$dev" --all --list-formats-ext --list-formats-out
  done
fi
if command -v sha256sum >/dev/null 2>&1; then (cd "$out" && sha256sum ./*.txt > SHA256SUMS); fi
printf "Local evidence: %s\nReview and redact before sharing; do not commit raw output.\n" "$out"
