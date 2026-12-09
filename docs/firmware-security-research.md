# Android Firmware Reverse Engineering & Security Laboratory

The original Android firmware provides a second research track focused on embedded security and software supply-chain analysis. Commodity TV boxes frequently contain undocumented software components, privileged applications and vendor-specific background services.

The purpose of the investigation is to characterize their actual behavior using reproducible evidence. No malware or backdoor conclusion is published without supporting evidence.

## Static analysis pipeline

```mermaid
flowchart TD
    IMG["Original firmware image"]
    SHA["SHA-256 fingerprint"]
    PART["Partition inventory"]
    FS["Filesystem extraction"]
    APK["APK analysis"]
    ELF["Native binary analysis"]
    DT["Device Tree / configuration"]
    FIND["Documented findings"]

    IMG --> SHA --> PART --> FS
    FS --> APK
    FS --> ELF
    FS --> DT
    APK --> FIND
    ELF --> FIND
    DT --> FIND
```

### Static research

- Firmware format.
- Partition layout.
- Boot images.
- Android system and vendor partitions.
- Native ELF binaries.
- APK files.
- Init scripts.
- Privileged services.
- Third-party libraries.
- Update mechanisms.
- Certificate stores.
- Embedded secrets (never publish their values).
- Persistence mechanisms.

### Dynamic research

- Process and service enumeration.
- Runtime-loaded libraries.
- Android permissions.
- Privileged execution.
- Filesystem activity.
- Background services.
- DNS requests.
- Outbound connections.
- Update behavior.
- Unexpected telemetry.
- Indicators of compromise.

Firmware acquisition depends on recovering a suitable original image or existing backup. The current working Armbian installation is not replaced solely to conduct Android firmware research.

## Security laboratory

The proposed isolated laboratory allows the original Android environment to be investigated without exposing production systems. It is an architecture, not a claim that the lab has already been deployed.

```mermaid
flowchart TD
    BOX["Authorized TV box"]
    VLAN["Isolated research VLAN"]
    FW["OPNsense firewall"]
    PCAP["Passive traffic capture"]
    PROXY["Controlled TLS proxy"]
    DNS["DNS monitoring"]
    ANALYSIS["Analysis workstation"]
    GH["Ghidra / JADX / Binwalk"]
    NET["Wireshark / Zeek"]
    IOC["YARA / IOC correlation"]
    REPORT["Research evidence"]

    BOX --> VLAN --> FW
    FW --> PCAP
    FW --> PROXY
    FW --> DNS
    PCAP --> ANALYSIS
    PROXY --> ANALYSIS
    DNS --> ANALYSIS
    ANALYSIS --> GH
    ANALYSIS --> NET
    ANALYSIS --> IOC
    GH --> REPORT
    NET --> REPORT
    IOC --> REPORT
```

### Security research objectives

- Firmware attack surface.
- Network service inventory.
- Endpoint fingerprinting.
- Protocol analysis.
- DNS behavior.
- Controlled MITM in the authorized lab.
- TLS configuration.
- Background telemetry.
- Privileged services.
- Persistence.
- Potential unwanted applications.
- Potential command-and-control indicators.
- Supply-chain risk.

The investigation distinguishes legitimate vendor functionality, insecure implementation, potentially unwanted behavior, suspicious artifacts and confirmed malicious behavior.

## Research toolchain

| Tool | Purpose |
|---|---|
| Ghidra | Native reverse engineering |
| JADX | Android application analysis |
| APKTool | APK inspection |
| Binwalk | Firmware analysis |
| YARA | Artifact classification |
| Readelf | ELF inspection |
| Wireshark | Network analysis |
| Zeek | Network metadata |
| ADB | Android runtime |
| OpenSSL | Crypto qualification |

## Integration with ADB IOC scanner

See [ADB IOC scanner](android-ioc-scanner.md) and [source code](../scripts/adb-ioc-scan.py). Start with existing read-only checks, correlate device-scoped network evidence and preserve results locally. Do not contact known malicious infrastructure or execute recovered payloads.

For hardware security primitives, SoC capabilities, boot chain and Linux driver research, see the [hardware and Linux branch](https://github.com/nad-c/x96-allwinner/tree/main).

## Planned research organization

```text
docs/
  android-ioc-scanner.md
  firmware-security-research.md
  security/                  # planned
    firmware-analysis.md
    network-analysis.md
    findings.md
threat-intelligence/         # planned
detection/                   # planned: YARA, Sigma, Suricata, Zeek
scripts/
  adb-ioc-scan.py
tests/
  test_adb_ioc_scan.py
evidence/                    # local only
```

## Roadmap

- [ ] Original firmware acquisition.
- [ ] Firmware fingerprinting.
- [ ] Partition inventory.
- [ ] Static analysis.
- [ ] Dynamic analysis.
- [ ] Network behavior investigation.
- [ ] Persistence analysis.
- [ ] Attack surface assessment.
- [ ] Documented security findings.

Follow [SECURITY.md](../SECURITY.md) for evidence handling and responsible research.
