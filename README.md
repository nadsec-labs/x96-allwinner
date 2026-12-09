# X96 Allwinner — Embedded Security Research

![Research](https://img.shields.io/badge/Research-Embedded_Security-black)
![Detection](https://img.shields.io/badge/Detection-ADB_IOC_Scanner-red)
![Status](https://img.shields.io/badge/Status-Active_Research-orange)

Android TV boxes provide a useful case study in embedded security and software supply-chain risk. This branch investigates the original Android firmware, privileged components, persistence mechanisms and network behavior of commodity TV boxes.

The hardware and Linux bring-up research is maintained separately in [main](https://github.com/nad-c/x96-allwinner/tree/main).

## Research tracks

| Area | Scope |
|---|---|
| Firmware reverse engineering | APK, ELF, native libraries and firmware integrity |
| Malware analysis | Corejava/BADBOX, Vo1d, BB2DOOR and BADBOX 3.0 |
| Threat intelligence | Public, sourced indicators of compromise |
| Threat hunting | Read-only ADB enumeration and IOC correlation |
| Network forensics | Device-scoped DNS, socket and firewall evidence |
| Detection engineering | Future YARA, Sigma, Suricata and Zeek rules |
| Supply-chain security | Firmware provenance, trusted baselines and reproducibility |

## Research methodology

- [Firmware reverse engineering and isolated security laboratory](docs/firmware-security-research.md)
- [ADB IOC scanner technical guide](docs/android-ioc-scanner.md)

## ADB IOC scanner

The existing Python scanner correlates selected public file, hash, package, process and network indicators without contacting malicious infrastructure or modifying the target.

```bash
adb devices -l
python scripts/adb-ioc-scan.py --serial DEVICE_SERIAL --out evidence/android-ioc-report.json
```

To correlate existing target-scoped firewall and DNS logs:

```bash
python scripts/adb-ioc-scan.py --serial DEVICE_SERIAL --network-log evidence/dns.log --network-log evidence/firewall.log --out evidence/android-ioc-correlated.json
```

See the [technical guide](docs/android-ioc-scanner.md) for requirements, coverage, interpretation, threat intelligence references and limitations.

The original Android environment is required for ADB scanning. Preserve the existing Armbian installation; do not reflash it merely to run this tool.

## Repository layout

```text
.
├── README.md
├── SECURITY.md
├── .gitignore
├── docs/
│   ├── android-ioc-scanner.md
│   └── firmware-security-research.md
├── scripts/
│   └── adb-ioc-scan.py
└── tests/
    └── test_adb_ioc_scan.py
```

## Validation

```bash
python -m py_compile scripts/adb-ioc-scan.py
python -m unittest discover -s tests -v
```

Real-device validation remains pending. The IOC corpus is a curated subset of public research. A negative result does not establish that the firmware is clean.

## Roadmap

- [x] Initial read-only ADB IOC scanner and documentation
- [x] Offline matching regression tests added
- [ ] Physical Android device validation
- [ ] Versioned and independently reviewable IOC corpus
- [ ] Offline firmware integrity baseline
- [ ] Static and dynamic analysis workflows
- [ ] Network detection rules and test fixtures
- [ ] Sanitized, reproducible findings

## Responsible research

Use only authorized devices in an isolated lab. Preserve evidence and keep credentials, raw captures, proprietary firmware and device-specific secrets out of Git. No automated remediation, root escalation or C2 contact is performed by the scanner.

See [SECURITY.md](SECURITY.md).
