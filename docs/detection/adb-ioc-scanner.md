# Android TV Box — Backdoor & C2 Detection

[Security home](../../README.md) · [Documentation](../README.md) · [IOC provenance](../threat-intelligence/sources.md)

## Purpose

This tool performs initial threat hunting on authorized Android TV boxes using an existing ADB connection. It is designed to find a curated subset of public indicators related to commodity Android firmware implants, ad fraud and residential proxy infrastructure. It is not an antivirus, forensic acquisition suite, exploit or remediation tool.

The original Android firmware and the current Armbian environment are separate research targets. Use an Android test device or compatible Android environment; do not overwrite a working Linux installation.

## Architecture

```mermaid
flowchart TD
    A["Authorized Android target"] --> B["Existing ADB connection"]
    B --> C["Read-only checks"]
    C --> D["Paths and hashes"]
    C --> E["Packages and processes"]
    C --> F["Logcat and sockets"]
    D --> G["IOC correlation"]
    E --> G
    F --> G
    H["Target-scoped DNS / firewall logs"] --> G
    I["Public IOC snapshot"] --> G
    G --> J["Local JSON report"]
```

## Requirements

- Python 3.9 or later; standard library only.
- Android SDK Platform Tools (`adb` in PATH).
- An explicitly authorized ADB target, preferably connected by USB in an isolated lab.
- Existing shell privileges. Root is not requested or enabled by the tool.

Get Platform Tools from [Android Developers](https://developer.android.com/tools/releases/platform-tools). Verify the target serial with `adb devices -l`. Do not expose ADB to the internet.

## Usage

From the repository root:

```bash
adb devices -l
python scripts/adb-ioc-scan.py --serial DEVICE_SERIAL --out evidence/android-ioc-report.json
```

On Windows use the same commands from PowerShell; replace `python` with `py -3` if needed.

The output must be a new path; existing reports are not overwritten. The scanner validates the ADB connection and Android SDK property before proceeding.

### Optional network correlation

Export text logs from OPNsense, a DNS resolver or other trusted capture source. Filter them to the target device and observation interval before scanning. Binary PCAP input is not supported.

```bash
python scripts/adb-ioc-scan.py --serial DEVICE_SERIAL --network-log evidence/dns.log --network-log evidence/firewall.log --out evidence/android-ioc-correlated.json
```

Network matching is local, with no DNS lookups, C2 connections or external API calls. Matches are textual references, not proof of successful communication. IP indicators may have been reassigned or shared; domain indicators can be historical.

## Detection scope

| Family | Coverage |
|---|---|
| Corejava / BADBOX | Known paths, native library sample hash, runtime markers and network references |
| BADBOX / PEACHPIT-related indicators | Selected packages and infrastructure |
| Android.Vo1d | Selected persistence paths, package and process names, published sample SHA-1 hashes and domains |
| BADBOX 2.0 / BB2DOOR | Selected JAR/OAT paths, library-name observation and domains |
| BADBOX 3.0 | Selected package, domains and IP references |

The IOC constants and source URLs are maintained in the scanner. Snapshot: 2026-12-09. This is a selected corpus, not complete campaign coverage. Some indicators are shared between campaigns. A model name alone is not evidence of infection; research on H616 or other devices does not establish compromise on the H6 target.

### Host checks

The scanner checks known filesystem paths such as `/data/system/Corejava`, `/system/xbin/vo1d`, `/system/xbin/wd`, and `/data/google/daemon`. It enumerates installed package identifiers and process names.

The Android runtime library is a legitimate system component. Its presence does not generate an alert. The scanner hashes selected paths, including both 32-bit and 64-bit `libandroid_runtime.so`, and compares digests to known malware samples. A nonmatching hash is not a trusted baseline.

Library names such as `libanl.so` are weak signals requiring further investigation. This implementation does not unpack APKs or scan every file or every installed library by hash.

### Runtime and security context

The scanner inventories Android version, security patch level, build tags, build type, shell identity, SELinux state and ADB-related properties. It searches recent Logcat output (up to 2,000 entries) and visible network sockets. It does not collect continuous traffic or automatically classify insecure configuration properties as malware.

## Report interpretation

| Field | Meaning |
|---|---|
| result | MATCHES_FOUND or NO_MATCH_OBSERVED |
| coverage | PARTIAL when a check is unavailable; SELECTED_CHECKS_COMPLETED otherwise |
| findings | Indicator, family, confidence, location and source URL |
| checks | Status of individual collection attempts |
| hashes | Digests returned by available device-side hash commands |
| device | Android properties and security context |

| Confidence | Meaning |
|---|---|
| high | Exact match with a published malware sample digest |
| medium | Published path, process, package or network reference |
| low | Weak artifact name requiring corroboration |

A protected directory, missing utility, unreadable log or unsupported command can reduce visibility. Android ADB output can be incomplete even when commands succeed. Treat coverage as a description of selected checks, not a guarantee of full visibility.

Illustrative report fragment (not a real scan):

```json
{
  "result": "MATCHES_FOUND",
  "coverage": "PARTIAL",
  "findings": [
    {
      "family": "Vo1d",
      "type": "path",
      "indicator": "/system/xbin/vo1d",
      "confidence": "medium",
      "location": "filesystem"
    }
  ]
}
```

Exit codes: 0 = no match observed; 1 = at least one match; 2 = invalid arguments or unavailable/non-Android target. Other failures may be reported by Python. An exit code of 0 is not a clean bill of health.

## Investigation workflow

1. Preserve the existing firmware and isolate the device.
2. Run the scanner and retain the original report locally.
3. Correlate findings with target-scoped firewall/DNS evidence and a trusted firmware image where available.
4. Review relevant binaries offline using Ghidra/JADX and verified hashes.
5. Document timestamps, device build, evidence provenance, limitations and reproducible conclusions.

Do not execute recovered payloads or visit reported domains. No automatic remediation is performed.

## Regression tests

```bash
python -m py_compile scripts/adb-ioc-scan.py
python -m unittest discover -s tests -v
```

The tests exercise domain boundaries, subdomains, case insensitivity and IPv4 matching without ADB or network access. Real-device validation is still required.

## Public threat intelligence and attribution

- [DesktopECHO — T95 firmware research](https://github.com/DesktopECHO/T95-H616-Malware)
- [DesktopECHO — H616 X29 malware analysis and sample hash](https://github.com/DesktopECHO/T95-H616-Malware/blob/main/T95-H616-X29-Malware-Analysis.md)
- [HUMAN Security — BADBOX and PEACHPIT](https://www.humansecurity.com/learn/blog/trojans-all-the-way-down-badbox-and-peachpit/)
- [Doctor Web — Android.Vo1d IOC list](https://github.com/DoctorWebLtd/malware-iocs/blob/master/Android.Vo1d/README.adoc)
- [HUMAN Security — BADBOX 2.0](https://www.humansecurity.com/learn/blog/satori-threat-intelligence-disruption-badbox-2-0/)
- [HUMAN Security — BADBOX 3.0](https://www.humansecurity.com/learn/blog/satori-threat-intelligence-disruption-badbox-3-0-hides-the-largest-ad-fraud-operation-ever-disclosed-inside-infected-tv-boxes/)

Reassess indicators against source reports before operational use. The tool does not automatically update its IOC corpus.

## Evidence handling and limitations

All scanning is restricted to authorized equipment. No app installation, root escalation, partition remount, SELinux modification, file deletion, malware execution or automatic network connection is requested. The scanner does not upload data.

The output contains device properties and potentially sensitive evidence; store it under the ignored `evidence/` directory, outside Git. Sanitize anything selected for publication.

Dormant or unknown implants, encrypted traffic, inaccessible paths and a compromised OS that falsifies command output can evade detection. Independent offline firmware analysis and passive network observation remain necessary.
