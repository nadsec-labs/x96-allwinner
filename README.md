# X96 Allwinner

**Hardware hacking · Embedded Linux · Defensive firmware research**

![SoC](https://img.shields.io/badge/SoC-Allwinner_H6-red) ![Arch](https://img.shields.io/badge/Architecture-ARM64-blue) ![Linux](https://img.shields.io/badge/Linux-Armbian-green) ![Status](https://img.shields.io/badge/Status-Research-orange)

I explore what inexpensive Android TV boxes can do beyond their original firmware: understand the silicon, bring up Linux, qualify the hardware and investigate embedded software supply-chain risks.

**Quick navigation:** [At a glance](#at-a-glance) · [Research projects](#research-projects) · [Lab](#research-lab) · [Quick start](#quick-start) · [Documentation](docs/README.md) · [Roadmap](ROADMAP.md) · [Changelog](CHANGELOG.md)

## At a glance

| | |
|---|---|
| Platform | Allwinner H6 / Cortex-A53 / Mali-T720 |
| Board reference | Tanix TX6; development target T95 MAX |
| Memory and storage | 4 GB / 32 GB advertised |
| Current OS | Armbian installed |
| Current focus | Board inventory, boot baseline, hardware qualification |
| Security research | [Dedicated cyber-research branch](https://github.com/nad-c/x96-allwinner/tree/cyber-research) |
| Measured results | [Baseline and limitations](BASELINE.md) |

## Research projects

### Hardware hacking & silicon

| Project | What it covers |
|---|---|
| [Board investigation](docs/hardware/platform.md) | PCB teardown, hardware variants and component identification. |
| [H6 silicon](docs/hardware/silicon.md) | CPU, interconnect, integrated I/O, accelerators and hardware security primitives. |
| [Power and memory](docs/hardware/power-memory.md) | Regulators, PMIC candidates, voltage domains, DRAM initialization and bandwidth. |
| [GPIO and UART](docs/hardware/gpio-debug.md) | Upstream pinmux, community captures and serial debugging references. |
| [FD650 and expansion](docs/hardware/expansion.md) | Front-panel display, GPIO, peripheral reuse and expansion candidates. |

### Embedded Linux & performance

| Project | What it covers |
|---|---|
| [Boot and kernel](docs/linux/boot-kernel.md) | Linux-sunxi, U-Boot, SPL, Device Tree and mainline driver integration. |
| [Graphics and multimedia](docs/linux/multimedia.md) | Mali-T720, Panfrost, hardware decoding, display engine and qualification. |
| [AC200 Ethernet](docs/linux/ethernet-ac200.md) | Fast Ethernet companion chip, historical patches and upstream work. |
| [Thermal and DVFS](docs/performance/thermal-dvfs.md) | Cooling, sustained workloads, frequency and temperature correlation. |
| [Hardware reuse](docs/guides/hardware-reuse.md) | Linux services, monitoring nodes and low-cost SBC alternatives. |

### Cybersecurity, blue team & firmware

| Project | What it covers |
|---|---|
| [Firmware reverse engineering](https://github.com/nad-c/x96-allwinner/blob/cyber-research/docs/firmware/reverse-engineering.md) | Static and dynamic Android research; methodology, not yet findings. |
| [ADB IOC scanner](https://github.com/nad-c/x96-allwinner/blob/cyber-research/scripts/adb-ioc-scan.py) | Read-only checks for documented Android malware indicators. |
| [Threat intelligence](https://github.com/nad-c/x96-allwinner/blob/cyber-research/docs/threat-intelligence/sources.md) | BADBOX, Vo1d, Corejava and BB2DOOR source references. |
| [Network forensics](https://github.com/nad-c/x96-allwinner/blob/cyber-research/docs/lab/network-laboratory.md) | Isolated lab design, DNS and traffic analysis. |

## Research lab

```mermaid
flowchart LR
    H["H6 / Armbian"] --> A["Hardware inventory"]
    A --> B["Linux qualification"]
    B --> C["Reuse"]
    D["Authorized Android target"] --> E["Isolated network"]
    E --> F["ADB / offline analysis"]
    F --> G["Evidence review"]
```

The two tracks share the same research goals but have separate working trees. Preserve the existing Linux installation; do not reflash it merely to investigate Android malware.

## Quick start

From the repository root on the authorized Armbian device:

```bash
sh scripts/collect-linux.sh
mkdir -p evidence
sh scripts/sample-thermal.sh 300 > evidence/thermal-idle.csv
```

See the [qualification guide](docs/guides/getting-started.md). Android tools are in the [security branch](https://github.com/nad-c/x96-allwinner/tree/cyber-research).

## Documentation & project health

| Resource | Purpose |
|---|---|
| [Documentation index](docs/README.md) | All technical notes and original qualification protocols |
| [Baseline](BASELINE.md) | What is established, what is upstream, what still needs testing |
| [Roadmap](ROADMAP.md) | Research milestones |
| [Changelog](CHANGELOG.md) | Significant repository changes |
| [Community work](docs/research/community.md) | Attribution and historical implementations |
| [References](docs/research/references.md) | Datasheets, drivers and upstream sources |
| [Contributing](CONTRIBUTING.md) | Reproducible research |
| [Security](SECURITY.md) | Evidence handling and disclosure |
| [Third-party material](THIRD_PARTY.md) | Attribution and reuse constraints |

The target is not a production-ready board port. Hardware tests, physical pin mapping and the active kernel baseline remain pending. Raw captures, firmware dumps, credentials and identifying data stay outside Git.

