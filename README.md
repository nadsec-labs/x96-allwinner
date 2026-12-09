# Android firmware research

The original Android firmware on cheap TV boxes is worth checking before putting them on a trusted network. BADBOX, Vo1d and other published investigations describe privileged software and unexpected connections on some devices.

This branch contains a small, read-only ADB scanner for known indicators. It is not a full malware scanner, and I haven't confirmed an infection on the box described in the [hardware notes](https://github.com/nadsec-labs/x96-allwinner/tree/main).

## ADB scanner

Requires Python 3.9 or later and ADB. Connect an authorized Android device first.

```sh
adb devices -l
python scripts/adb-ioc-scan.py --serial DEVICE_SERIAL --out evidence/android-ioc-report.json
```

The script checks selected paths, packages, processes, file hashes and network references. It can also search existing DNS and firewall logs. It doesn't install anything or connect to known malicious servers.

See the [scanner documentation](docs/detection/adb-ioc-scanner.md) for the full list of checks, report fields and limitations. A negative result does not mean the firmware is clean.

Offline matching tests:

```sh
python -m unittest discover -s tests -v
```

The scanner still needs testing against a physical Android device.

## Notes

- [Firmware extraction and analysis](docs/firmware/reverse-engineering.md)
- [Published malware indicators and sources](docs/threat-intelligence/sources.md)
- [Isolated network setup](docs/lab/network-laboratory.md)
- [Work remaining](ROADMAP.md)

Keep the running Armbian installation intact. Use an existing firmware backup or a separate Android box for this investigation.

[Security reporting](SECURITY.md)
