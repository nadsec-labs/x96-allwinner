# Android firmware reverse engineering

[Security home](../../README.md) · [Documentation](../README.md)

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

## Integration with ADB IOC scanner

See [ADB IOC scanner](../detection/adb-ioc-scanner.md) and [source code](../../scripts/adb-ioc-scan.py). Start with existing read-only checks, correlate device-scoped network evidence and preserve results locally. Do not contact known malicious infrastructure or execute recovered payloads.

For hardware security primitives, SoC capabilities, boot chain and Linux driver research, see the [hardware and Linux branch](https://github.com/nad-c/x96-allwinner/tree/main).

See the [isolated laboratory design](../lab/network-laboratory.md) and [evidence policy](../../SECURITY.md).
