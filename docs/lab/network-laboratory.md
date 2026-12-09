# Isolated network security laboratory

[Security home](../../README.md) · [Documentation](../README.md)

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

See [firmware methodology](../firmware/reverse-engineering.md), [ADB detection](../detection/adb-ioc-scanner.md) and [evidence policy](../../SECURITY.md).
