# Security research baseline

| Item | Status |
|---|---|
| ADB scanner | Source available; no new functional changes in this reorganization |
| Offline tests | Existing tests preserved; not rerun in this restructuring |
| IOC corpus | Curated constants in scanner; independent update process planned |
| Original Android firmware | Acquisition and trusted baseline pending |
| Physical Android test | Pending |
| Isolated network | Design documented; deployment and captures not verified |
| Malware findings on target | None established |

See [scanner guide](docs/detection/adb-ioc-scanner.md), [IOC provenance](docs/threat-intelligence/sources.md) and [roadmap](ROADMAP.md). Do not interpret absence of an IOC match as firmware integrity.
