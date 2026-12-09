# Threat intelligence & IOC provenance

The IOC lists live in [adb-ioc-scan.py](../../scripts/adb-ioc-scan.py), in `SOURCES`, `PATHS`, `DOMAINS`, `IPS`, `PACKAGES`, `SHA256` and `SHA1`. I haven't split them into a separate data file yet.

| Campaign | Research focus |
|---|---|
| Corejava / BADBOX | System implant, persistence, native libraries and C2 references |
| BADBOX / PEACHPIT | Selected package and network indicators |
| Android.Vo1d | Persistence artifacts, sample digests and infrastructure |
| BB2DOOR / BADBOX 2.0 | Native libraries, JAR payloads and network references |
| BADBOX 3.0 | Selected packages and infrastructure |

Old IP addresses may change hands, and a package name can be reused. A matching sample hash is stronger evidence than a string in a log. The scanner does not look up or contact these addresses.

## Public threat intelligence and attribution

- [DesktopECHO — T95 firmware research](https://github.com/DesktopECHO/T95-H616-Malware)
- [DesktopECHO — H616 X29 malware analysis and sample hash](https://github.com/DesktopECHO/T95-H616-Malware/blob/main/T95-H616-X29-Malware-Analysis.md)
- [HUMAN Security — BADBOX and PEACHPIT](https://www.humansecurity.com/learn/blog/trojans-all-the-way-down-badbox-and-peachpit/)
- [Doctor Web — Android.Vo1d IOC list](https://github.com/DoctorWebLtd/malware-iocs/blob/master/Android.Vo1d/README.adoc)
- [HUMAN Security — BADBOX 2.0](https://www.humansecurity.com/learn/blog/satori-threat-intelligence-disruption-badbox-2-0/)
- [HUMAN Security — BADBOX 3.0](https://www.humansecurity.com/learn/blog/satori-threat-intelligence-disruption-badbox-3-0-hides-the-largest-ad-fraud-operation-ever-disclosed-inside-infected-tv-boxes/)

Check the original reports before using old indicators. There are no automatic IOC updates.

See [detection scope and confidence](../detection/adb-ioc-scanner.md#report-interpretation).
