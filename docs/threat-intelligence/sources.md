# Threat intelligence & IOC provenance

[Security home](../../README.md) · [Documentation](../README.md)

The scanner uses a curated public IOC snapshot. Its Python constants (`SOURCES`, `PATHS`, `DOMAINS`, `IPS`, `PACKAGES`, `SHA256`, `SHA1`) remain the single executable source of truth in [adb-ioc-scan.py](../../scripts/adb-ioc-scan.py). A separate machine-readable corpus is planned, not yet implemented.

| Campaign | Research focus |
|---|---|
| Corejava / BADBOX | System implant, persistence, native libraries and C2 references |
| BADBOX / PEACHPIT | Selected package and network indicators |
| Android.Vo1d | Persistence artifacts, sample digests and infrastructure |
| BB2DOOR / BADBOX 2.0 | Native libraries, JAR payloads and network references |
| BADBOX 3.0 | Selected packages and infrastructure |

An IOC hit is an investigative lead. Historical addresses can change ownership and package names alone are not proof of infection. Exact sample hashes have a different evidentiary value from textual references. No lookup or contact with malicious infrastructure is performed.

## Public threat intelligence and attribution

- [DesktopECHO — T95 firmware research](https://github.com/DesktopECHO/T95-H616-Malware)
- [DesktopECHO — H616 X29 malware analysis and sample hash](https://github.com/DesktopECHO/T95-H616-Malware/blob/main/T95-H616-X29-Malware-Analysis.md)
- [HUMAN Security — BADBOX and PEACHPIT](https://www.humansecurity.com/learn/blog/trojans-all-the-way-down-badbox-and-peachpit/)
- [Doctor Web — Android.Vo1d IOC list](https://github.com/DoctorWebLtd/malware-iocs/blob/master/Android.Vo1d/README.adoc)
- [HUMAN Security — BADBOX 2.0](https://www.humansecurity.com/learn/blog/satori-threat-intelligence-disruption-badbox-2-0/)
- [HUMAN Security — BADBOX 3.0](https://www.humansecurity.com/learn/blog/satori-threat-intelligence-disruption-badbox-3-0-hides-the-largest-ad-fraud-operation-ever-disclosed-inside-infected-tv-boxes/)

Reassess indicators against source reports before operational use. The tool does not automatically update its IOC corpus.

See [detection scope and confidence](../detection/adb-ioc-scanner.md#report-interpretation).
