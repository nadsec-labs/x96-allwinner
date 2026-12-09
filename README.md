# X96 Allwinner

**Hardware hacking · Embedded Linux · Firmware security**

![SoC](https://img.shields.io/badge/SoC-Allwinner_H6-red) ![Arch](https://img.shields.io/badge/ARM64-Cortex--A53-blue) ![Linux](https://img.shields.io/badge/Linux-Armbian-green) ![Status](https://img.shields.io/badge/Status-Active_Research-orange)

> Understand the silicon. Reclaim the hardware.

A low-cost Android TV box can become a useful ARM64 Linux node. This project investigates the Allwinner H6 ecosystem, from BootROM and DRAM initialization to GPIO expansion, hardware acceleration and firmware integrity.

Armbian is already installed. The current work is hardware qualification, not another blind flash.

## Explore the project

| Research area | Documentation |
|---|---|
| PCB & hardware | [Board revisions and teardown](docs/hardware/platform.md) |
| Silicon architecture | [CPU, buses, I/O and Crypto Engine](docs/hardware/silicon.md) |
| Power & memory | [PMIC, regulators and DRAM](docs/hardware/power-memory.md) |
| GPIO & UART | [Pinmux, community captures and debug pads](docs/hardware/gpio-debug.md) |
| Hardware expansion | [FD650, GPIO and peripherals](docs/hardware/expansion.md) |
| Graphics & media | [Mali-T720, Panfrost, Cedrus, Hantro and DE3](docs/linux/multimedia.md) |
| Networking | [AC200 PHY and upstream patches](docs/linux/ethernet-ac200.md) |
| Embedded Linux | [Linux-sunxi, U-Boot, Device Tree and kernel](docs/linux/boot-kernel.md) |
| Performance | [Thermal limits and DVFS](docs/performance/thermal-dvfs.md) |
| Security research | [Firmware, BADBOX, Vo1d and ADB IOC scanner → cyber-research](https://github.com/nad-c/x96-allwinner/tree/cyber-research) |

[Complete documentation](docs/README.md) · [Research roadmap](ROADMAP.md) · [Community research](docs/research/community.md) · [Technical references](docs/research/references.md)

## Target platform

| Component | Reference |
|---|---|
| SoC | Allwinner H6 |
| CPU | 4 × Cortex-A53, ARM64 |
| GPU | Mali-T720 MP2 |
| Multimedia | Dedicated VPU, DE3 display engine |
| Memory / storage | 4 GB / 32 GB advertised |
| Board reference | Tanix TX6 |
| Development target | T95 MAX / NN33951-MAX |
| OS | Armbian |

Physical regulator, DRAM chip and PCB mapping remain to be confirmed. Silicon capabilities are not equivalent to validated Linux features.

## Project architecture

```mermaid
flowchart LR
    H["H6 hardware"] --> L["Linux bring-up"]
    L --> P["Performance qualification"]
    P --> R["Practical reuse"]
    H --> S["Firmware security research"]
    S --> I["IOC detection / forensics"]
```

The hardware track lives on **main**. Android threat hunting and firmware analysis live on **[cyber-research](https://github.com/nad-c/x96-allwinner/tree/cyber-research)**.

## Quick start

Run from the root of a local checkout on the authorized Armbian device:

```bash
sh scripts/collect-linux.sh
mkdir -p evidence
sh scripts/sample-thermal.sh 300 > evidence/thermal-idle.csv
```

See the [qualification guide](docs/guides/getting-started.md) before further experiments. For Android ADB scanning, switch to [the security branch](https://github.com/nad-c/x96-allwinner/tree/cyber-research). Do not reflash the working Linux installation just to run an Android scan.

## Project layout

```text
docs/
  hardware/       PCB, silicon, GPIO, power, DRAM
  linux/          Bootloader, kernel, media, Ethernet
  performance/    Thermal and DVFS
  guides/         Qualification and reuse
  research/       Community work and references
scripts/          Existing passive collectors
ROADMAP.md        Research progress
CONTRIBUTING.md   Contribution and evidence rules
```

Existing qualification protocols are retained in the documentation index. Raw evidence, logs, firmware dumps and secrets stay outside Git. No device-level qualification is implied by a documented reference.

**[Documentation index](docs/README.md) · [Cyber research](https://github.com/nad-c/x96-allwinner/tree/cyber-research)**
