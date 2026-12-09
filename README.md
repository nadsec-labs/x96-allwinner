# X96 Allwinner — Embedded Security

**Firmware reverse engineering · Threat intelligence · Detection engineering · Network forensics**

![Research](https://img.shields.io/badge/Research-Embedded_Security-black) ![ADB](https://img.shields.io/badge/ADB-Read_Only-green) ![Status](https://img.shields.io/badge/Status-Research-orange)

A defensive investigation of commodity Android TV box firmware and the software supply chain behind it.

**Quick navigation:** [At a glance](#at-a-glance) · [Research projects](#research-projects) · [Quick start](#quick-start) · [Documentation](docs/README.md) · [Roadmap](ROADMAP.md) · [Hardware track](https://github.com/nad-c/x96-allwinner/tree/main)

## At a glance

| | |
|---|---|
| Target | Authorized Android TV boxes |
| Current tool | Read-only ADB IOC scanner |
| Intelligence | Curated public IOC snapshot |
| Analysis | Local filesystem, package, process, hash and network checks |
| Maturity | Tool and offline tests available; physical validation pending |
| Evidence | Local, device-scoped and sanitized before publication |

## Research projects

### Firmware & malware analysis

| Project | What it does |
|---|---|
| [Firmware methodology](docs/firmware/reverse-engineering.md) | Plans for static and dynamic APK, ELF, system library and persistence analysis. |
| [Campaign intelligence](docs/threat-intelligence/sources.md) | Public BADBOX, Corejava, Vo1d and BB2DOOR references and IOC provenance. |

### Blue team & detection engineering

| Project | What it does |
|---|---|
| [ADB IOC scanner](scripts/adb-ioc-scan.py) | Checks selected public indicators through an existing authorized ADB session. |
| [Scanner guide](docs/detection/adb-ioc-scanner.md) | Usage, network-log correlation, report interpretation and limitations. |
| [Regression tests](tests/test_adb_ioc_scan.py) | Offline network indicator matching checks. |
| [Detection roadmap](ROADMAP.md) | Planned versioned IOC corpus, integrity baseline and network detection rules. |

### Network research

| Project | What it does |
|---|---|
| [Security laboratory](docs/lab/network-laboratory.md) | Proposed VLAN isolation, DNS and traffic monitoring, controlled analysis and evidence preservation. |

## Quick start

Python 3.9+ and ADB are required. Run from this branch's root:

```bash
adb devices -l
python scripts/adb-ioc-scan.py --serial DEVICE_SERIAL --out evidence/android-ioc-report.json
```

Offline tests:

```bash
python -m unittest discover -s tests -v
```

See the [scanner guide](docs/detection/adb-ioc-scanner.md) for target-scoped firewall and DNS correlation. Do not contact C2 infrastructure, modify the target or reflash a working Armbian installation to use the scanner.

## Documentation & project health

| Resource | Purpose |
|---|---|
| [Documentation index](docs/README.md) | Technical research notes |
| [Baseline](BASELINE.md) | Current evidence and validation gaps |
| [Roadmap](ROADMAP.md) | Planned work |
| [Changelog](CHANGELOG.md) | Repository history |
| [Security policy](SECURITY.md) | Evidence handling and disclosure |
| [Third-party material](THIRD_PARTY.md) | IOC attribution and reuse constraints |

A match is a lead, not an automatic malware verdict. A negative result is not proof of a clean firmware image. No device infection has been established by this repository.

