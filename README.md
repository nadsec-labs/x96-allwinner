# X96 Allwinner — Embedded Security

![Research](https://img.shields.io/badge/Research-Embedded_Security-black) ![Detection](https://img.shields.io/badge/Detection-ADB_IOC_Scanner-red) ![Status](https://img.shields.io/badge/Status-Active_Research-orange)

> Investigate the firmware. Trace the behavior. Preserve the evidence.

An isolated research track for Android TV box firmware, supply-chain security, publicly documented malware indicators and defensive network analysis.

**[Hardware & Linux → main](https://github.com/nad-c/x96-allwinner/tree/main)**

## Research areas

| Track | Start here |
|---|---|
| Firmware reverse engineering | [Static and dynamic analysis](docs/firmware/reverse-engineering.md) |
| Threat intelligence | [BADBOX, Corejava, Vo1d and BB2DOOR sources](docs/threat-intelligence/sources.md) |
| Detection engineering | [ADB IOC scanner guide](docs/detection/adb-ioc-scanner.md) |
| Network forensics | [Isolated laboratory, DNS and traffic analysis](docs/lab/network-laboratory.md) |

[Documentation index](docs/README.md) · [Roadmap](ROADMAP.md) · [Security policy](SECURITY.md)

## Available tool — ADB IOC scanner

A read-only Python tool for authorized Android devices. It checks selected persistence paths, package and process identifiers, known malware hashes, visible network references and existing text logs.

- [Source code](scripts/adb-ioc-scan.py)
- [Offline regression tests](tests/test_adb_ioc_scan.py)
- [Detection coverage and report interpretation](docs/detection/adb-ioc-scanner.md)

```bash
adb devices -l
python scripts/adb-ioc-scan.py --serial DEVICE_SERIAL --out evidence/android-ioc-report.json
```

Run from the root of this branch. Python 3.9+ and ADB are required. The scanner needs an existing authorized Android connection; do not reflash Armbian to use it.

```bash
python -m unittest discover -s tests -v
```

Real-device validation remains pending. A negative result does not establish firmware integrity.

## Research workflow

```mermaid
flowchart LR
    A["Authorized Android target"] --> B["Read-only acquisition"]
    B --> C["IOC correlation"]
    B --> D["Firmware analysis"]
    C --> E["Evidence review"]
    D --> E
    F["Isolated network logs"] --> E
```

## Layout

```text
docs/
  firmware/             Reverse engineering methodology
  threat-intelligence/  Campaign sources and IOC provenance
  detection/            Scanner operation and coverage
  lab/                  Network research architecture
scripts/                Existing ADB scanner
tests/                  Existing offline tests
ROADMAP.md              Planned research
SECURITY.md             Evidence and disclosure rules
```

Keep firmware dumps, raw captures and device-specific evidence local. This branch is an organizational boundary, not a confidentiality boundary. No malware or backdoor conclusion is published without reproducible evidence.

