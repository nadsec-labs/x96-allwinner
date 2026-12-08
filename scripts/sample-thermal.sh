#!/bin/sh
# Passive thermal and DVFS sampling; does not launch a workload.
set -eu
umask 077
duration=${1:-60}
case "$duration" in ""|*[!0-9]*) echo "Usage: sh sample-thermal.sh seconds" >&2; exit 2;; esac
[ "$duration" -ge 1 ] && [ "$duration" -le 1800 ] || exit 2
printf "epoch_s,source,metric,value\n"
i=0
while [ "$i" -lt "$duration" ]; do
  t=$(date +%s)
  for f in /sys/class/thermal/thermal_zone*/temp /sys/class/thermal/cooling_device*/cur_state /sys/devices/system/cpu/cpufreq/policy*/scaling_cur_freq /sys/devices/system/cpu/cpufreq/policy*/scaling_max_freq /sys/class/devfreq/*/cur_freq; do
    [ -r "$f" ] || continue
    v=$(cat "$f" 2>/dev/null) || continue
    case "$v" in ""|*[!0-9-]*) continue;; esac
    printf "%s,%s,%s,%s\n" "$t" "$(basename "$(dirname "$f")")" "$(basename "$f")" "$v"
  done
  i=$((i + 1))
  sleep 1
done
