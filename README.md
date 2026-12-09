# X96 Allwinner — Hardware Hacking & Embedded Linux Research

![SoC](https://img.shields.io/badge/SoC-Allwinner_H6-red)
![Architecture](https://img.shields.io/badge/Architecture-ARM64-blue)
![Linux](https://img.shields.io/badge/Linux-Armbian-green)
![Upstream](https://img.shields.io/badge/Upstream-Linux--sunxi-orange)
![GPU](https://img.shields.io/badge/GPU-Mali_T720-purple)
![Bootloader](https://img.shields.io/badge/Bootloader-U--Boot-black)
![Research](https://img.shields.io/badge/Research-Hardware_RE-darkred)
![Status](https://img.shields.io/badge/Status-Active_Research-yellow)

> Beyond Android: exploring the silicon, reverse engineering
> the hardware and building a reusable Linux platform.

## Research branches

| Branch | Scope |
|---|---|
| [main](https://github.com/nad-c/x96-allwinner/tree/main) | Hardware hacking, embedded Linux, silicon capabilities and board support |
| [cyber-research](https://github.com/nad-c/x96-allwinner/tree/cyber-research) | Android firmware security, malware analysis, CTI, IOC scanning and network forensics |

The Android [ADB IOC scanner](https://github.com/nad-c/x96-allwinner/blob/cyber-research/scripts/adb-ioc-scan.py), its documentation and tests, and the [firmware security laboratory](https://github.com/nad-c/x96-allwinner/blob/cyber-research/docs/firmware-security-research.md) are maintained in `cyber-research`. Hardware security primitives remain part of the silicon investigation on this branch.

## Table of Contents

- [Overview](#overview)
- [Target Hardware](#target-hardware)
- [PCB Reverse Engineering](#pcb-reverse-engineering)
- [Allwinner H6 Architecture](#allwinner-h6-architecture)
- [CPU Complex](#cpu-complex)
- [GPU Architecture](#gpu-architecture)
- [Video Processing Unit](#video-processing-unit)
- [Display Engine](#display-engine)
- [Integrated I/O Complex](#integrated-io-complex)
- [AC200 Companion Chip](#ac200-companion-chip)
- [Power Management](#power-management)
- [DRAM Architecture](#dram-architecture)
- [GPIO and Pinmux](#gpio-and-pinmux)
- [UART Reverse Engineering](#uart-reverse-engineering)
- [FD650 Front Panel Display](#fd650-front-panel-display)
- [Hardware Expansion](#hardware-expansion)
- [Linux-sunxi](#linux-sunxi)
- [Boot Chain Engineering](#boot-chain-engineering)
- [Device Tree Engineering](#device-tree-engineering)
- [Kernel Development](#kernel-development)
- [Thermal Engineering](#thermal-engineering)
- [Hardware Security](#hardware-security)
- [Research Toolchain](#research-toolchain)
- [Community Contributions](#community-contributions)
- [Hardware Repurposing](#hardware-repurposing)
- [Getting Started](#getting-started)
- [Repository Structure](#repository-structure)
- [Roadmap](#roadmap)
- [Technical References](#technical-references)

---

## Overview

Android TV boxes are an interesting source of underexploited embedded hardware.

Behind an inexpensive plastic enclosure lies a complete ARM64 computing platform, including multiple CPU cores, shared memory, flash storage, graphics acceleration, dedicated video engines, cryptographic hardware and peripheral controllers.

Instead of relying exclusively on conventional single-board computers, this project explores the potential of repurposing these readily available devices for general-purpose Linux workloads.

The project combines:

- Hardware reverse engineering.
- Embedded Linux development.
- Linux-sunxi board support engineering.
- Bootloader and kernel development.
- GPIO and peripheral exploration.
- GPU and VPU acceleration.
- Thermal and power management.
- Hardware reuse.
- Complementary firmware security research in the dedicated cyber branch.

Armbian is already installed on the development platform.

Current research extends beyond the initial Linux bring-up, focusing on understanding the silicon, identifying hardware limitations, improving driver support and qualifying practical workloads.

The objective is a maintainable Linux platform rather than a collection of undocumented vendor-specific workarounds.

---

## Target Hardware

The repository retains its historical `x96-allwinner` name.

Development currently focuses on the Allwinner H6 ecosystem, using the Tanix TX6 board configuration as the reference for the T95 MAX development platform.

| Component | Specification / Reference |
|---|---|
| Commercial reference | T95 MAX / NN33951-MAX |
| SoC | Allwinner H6 |
| Platform | sun50i-h6 |
| CPU | Quad-core ARM Cortex-A53 |
| Architecture | ARMv8-A / AArch64 |
| Reference frequency | Up to 1.8 GHz |
| GPU | Mali-T720 MP2 |
| Display engine | Allwinner DE3.0 |
| Video engines | Hardware decoding and encoding |
| RAM | 4 GB advertised |
| Reference DRAM | DDR3-1333 |
| Reference DRAM clock | 648 MHz |
| Internal storage | 32 GB advertised |
| Ethernet | AC200 reference |
| Bluetooth | RTL8822CS reference |
| Front display | FD650 reference |
| Bootloader | U-Boot sunxi |
| Linux distribution | Armbian |
| Device Tree | `sun50i-h6-tanix-tx6` |

Commercial specifications, upstream hardware descriptions and physical component identification are treated as separate sources of information. The tables and community findings below are research references; runtime functionality and actual PCB components are not established until measured on the development board. The linked upstream revisions, specifications and remote photographs should be checked when used in a build or hardware procedure.

---

## PCB Reverse Engineering

### Reference board photographs

[![Tanix TX6 PCB top](https://forum.armbian.com/uploads/monthly_2020_06/tanix-tx-6-board.jpg.afe215967983dfd2b457dba99eb5af8e.jpg)](https://forum.armbian.com/topic/12162-single-armbian-image-for-rk-aml-aw-aarch64-armv8/page/32/)

*Figure 1 — Tanix TX6 reference PCB, CS_H6_TX28_V2.3. Photograph: Armbian community.*

[![Tanix TX6 PCB bottom](https://data.znds.com/attachment/forum/202206/18/195752v0bvi5ffvcwi55q3.jpg)](https://www.znds.com/tv-1219180-1-1.html)

*Figure 2 — Reverse side of a TX6 4+32 GB board. Photograph: ZNDS community.*

The available photographs reveal several hardware layouts within the H6 TV box ecosystem.

PCB revisions are particularly important because different manufacturing runs may use different:

- DRAM chips.
- eMMC devices.
- Wireless modules.
- Voltage regulators.
- Debug interfaces.
- GPIO routing.
- Cooling systems.

### Teardown research

[![Tanix TX6 teardown](https://www.kirich.blog/uploads/posts/2019-01/1548067029_16img_0652-kopiya.jpg)](https://www.kirich.blog/en/reviews/tv-boxes/695-tanix-tx6-tv-box-another-option-based-on-the-allwinner-h6.html)

*Figure 3 — Internal layout and cooling assembly. Source: Kirich, January 2019.*

The technical teardown describes a board containing eight Samsung memory devices distributed across both PCB surfaces, Samsung flash storage and an Fn-Link 6222 wireless module.

It also documents the original thermal assembly, front-panel display and discrete power circuitry. These observations provide a comparison point for physical component identification.

### Hardware investigation

```text
PCB
 |
 +-- SoC identification
 |
 +-- Memory
 |    +-- DRAM manufacturer
 |    +-- Density and organization
 |    +-- eMMC identification
 |
 +-- Power
 |    +-- Switching regulators
 |    +-- Voltage domains
 |    +-- PMIC identification
 |
 +-- Connectivity
 |    +-- AC200
 |    +-- Wi-Fi / Bluetooth
 |    +-- USB / HDMI
 |
 +-- Debug
      +-- UART pads
      +-- GPIO test points
      +-- Recovery interfaces
```

The reference photographs are not a substitute for inspecting the actual development board. Third-party photographs are linked to their original sources rather than copied into the repository.

---

## Allwinner H6 Architecture

The H6 is a multimedia-oriented System-on-Chip integrating multiple autonomous hardware engines around an ARM64 CPU cluster.

### Silicon block diagram

```mermaid
flowchart TB
    CPU["4x Cortex-A53"]
    BUS["System interconnect"]
    RAM["32-bit DRAM controller"]
    GPU["Mali-T720 GPU"]
    VE["Video decoder / encoder"]
    DE["Display Engine 3.0"]
    IO["Integrated I/O complex"]
    CE["Crypto Engine"]
    SYS["System management"]
    MEM["DDR memory"]
    HDMI["HDMI 2.0a"]
    USB["USB 2.0 / 3.0"]
    MMC["SD / eMMC / SDIO"]
    NET["Ethernet / AC200"]
    GPIO["GPIO / UART / SPI / I2C"]

    CPU --- BUS
    GPU --- BUS
    VE --- BUS
    DE --- BUS
    RAM --- BUS
    CE --- BUS
    SYS --- BUS
    IO --- BUS

    RAM --- MEM
    DE --- HDMI
    IO --- USB
    IO --- MMC
    IO --- NET
    IO --- GPIO
```

This diagram represents the logical subsystem architecture, rather than the physical PCB routing.

See the official silicon block diagram in the [Allwinner H6 V200 Datasheet](https://files.pine64.org/doc/datasheet/pine-h64/Allwinner_H6%20V200_Datasheet_V1.1.pdf#page=25).

### Functional subsystem overview

| Subsystem | Hardware IP |
|---|---|
| General computation | Cortex-A53 cluster |
| Graphics computation | Mali-T720 |
| Video decoding | Dedicated video engines |
| Video encoding | Dedicated encoder |
| Display | DE3.0 |
| Cryptography | Crypto Engine |
| Memory | DDR controller |
| Memory access | DMA / IOMMU |
| Interrupts | ARM GIC |
| Clock management | CCU |
| Power management | PRCM |
| Thermal monitoring | THS |
| GPIO management | PIO / R_PIO |
| Ethernet | EMAC / AC200 PHY |
| Storage | MMC / NAND |
| High-speed expansion | USB 3.0 / PCIe |
| Silicon identification | SID |
| Boot | BootROM / FEL |

Each hardware block has distinct clock, reset, power and driver dependencies.

A successful Linux boot does not establish that every hardware engine is operational.

---

## CPU Complex

| Feature | Specification / reference |
|---|---|
| CPU | ARM Cortex-A53 |
| Core count | 4 |
| Instruction set | ARMv8-A |
| Execution modes | AArch64 / AArch32 |
| SIMD | ARM NEON |
| L1 instruction cache | 32 KB per core |
| L1 data cache | 32 KB per core |
| Shared L2 cache | 512 KB |
| Reference OPP ceiling | 1.8 GHz |
| Virtualization architecture | ARM EL2 |
| Security extensions | TrustZone |
| Frequency scaling | CPUFreq / DVFS |

The Cortex-A53 cluster provides a reasonable foundation for lightweight Linux services and embedded workloads.

Research focuses on sustained rather than advertised performance:

- Single-thread and multicore throughput.
- Memory latency and bandwidth.
- NEON acceleration.
- CPU frequency scaling.
- Interrupt handling.
- Context switching.
- Hardware cryptography.
- Virtualization feasibility.
- Performance per watt.
- Thermal stability.

Virtualization depends on the exception level exposed by the boot firmware and kernel configuration.

---

## GPU Architecture

### ARM Mali-T720 MP2

The Mali-T720 belongs to the ARM Midgard GPU family. It shares system memory with the CPU, video engines and display subsystem.

| Feature | Specification |
|---|---|
| GPU | Mali-T720 MP2 |
| Architecture | Midgard |
| Shader cores | 2 |
| Memory | Shared DRAM |
| Kernel driver | Panfrost |
| Userspace driver | Mesa |
| OpenGL ES under Mesa | 2.0 |
| Desktop OpenGL | 2.1 |
| OpenCL | Rusticl, build-dependent; to qualify |
| Vulkan | No PanVK support for T720 |

Vendor graphics specifications and open-source driver capabilities must not be confused.

### Graphics software stack

```mermaid
flowchart TD
    APP["Linux Application"]
    API["OpenGL / EGL"]
    MESA["Mesa Gallium"]
    PAN["Panfrost"]
    DRM["Linux DRM"]
    GPU["Mali-T720"]
    RAM["Shared DRAM"]

    APP --> API --> MESA --> PAN --> DRM --> GPU
    GPU <--> RAM
```

### Community research

The open-source Panfrost project provides the foundation for GPU acceleration on the H6. The historical ktkd Linux 5.7 port also documents functional OpenGL ES acceleration on an H6 TV box.

- [Mesa Panfrost documentation](https://docs.mesa3d.org/drivers/panfrost.html)
- [Historical H6 kernel port](https://github.com/ktkd/linux-5.7-h6-mainline)

### Runtime qualification

```bash
ls -l /dev/dri

glxinfo -B

eglinfo
```

GPU qualification includes:

- DRM device initialization.
- Hardware renderer detection.
- EGL support.
- OpenGL ES extensions.
- Shader throughput.
- GPU clock management.
- GPU thermal behavior.
- Memory bandwidth.
- Desktop acceleration.
- Graphics and video workload contention.

A renderer identifying itself as `llvmpipe` indicates software rendering rather than Mali hardware acceleration.

---

## Video Processing Unit

The H6 integrates dedicated video processing hardware that operates independently of the Mali GPU.

The distinction between graphics rendering, video decoding, encoding and display composition is essential.

### Hardware decoding

Conservative capability references from the H6 V200 datasheet; the precise profiles and limits must be validated:

| Codec | Resolution / Frame rate |
|---|---|
| H.265 / HEVC Main10 | 4K / 60 FPS |
| H.264 / AVC | 4K / 30 FPS |
| VP9 Profile 0/2 | 4K / 30 FPS |
| VP8 | 1080p / 60 FPS |
| MPEG-1 | 1080p / 60 FPS |
| MPEG-2 | 1080p / 60 FPS |
| MPEG-4 | 1080p / 60 FPS |
| H.263 | 1080p / 60 FPS |
| VC-1 | 1080p / 60 FPS |
| AVS / AVS+ | 1080p / 60 FPS |
| Xvid | 1080p / 60 FPS |
| AV1 | No dedicated decoder documented |

### Hardware encoding

| Codec | Datasheet capability reference |
|---|---|
| H.264 | 1080p / 60 FPS |
| JPEG | Up to 4080 × 4080 |
| HEVC | Not documented |
| AV1 | Not documented |

Earlier H6 commercial briefs mention higher multimedia limits. The V200 technical datasheet is used as the conservative qualification reference.

### Linux driver architecture

```mermaid
flowchart TD
    APP["FFmpeg / GStreamer / Kodi"]
    API["V4L2 Request API"]
    CED["Cedrus"]
    HAN["Hantro G2"]
    DEC["Hardware decoding"]
    BUF["DMA-BUF"]
    DRM["DRM / KMS"]
    DISP["DE3.0 / HDMI"]

    APP --> API
    API --> CED
    API --> HAN
    CED --> DEC
    HAN --> DEC
    DEC --> BUF --> DRM --> DISP
```

### Research matrix

| Function | Linux candidate | Target status |
|---|---|---|
| H.264 decoding | Cedrus | To qualify |
| HEVC decoding | Cedrus | To qualify |
| HEVC Main10 | Cedrus | To qualify |
| VP9 decoding | Hantro G2 | To qualify |
| Video encoding | Separate research | Open |
| Zero-copy pipeline | DMA-BUF | To qualify |
| Display presentation | DRM/KMS | To qualify |

### Runtime enumeration

```bash
v4l2-ctl --list-devices

media-ctl -p

ffmpeg -hwaccels
```

Codec qualification requires measurements of:

- Resolution and frame rate.
- Dropped frames.
- Decoder initialization.
- CPU utilization.
- Memory utilization.
- Temperature.
- Power consumption.
- Audio/video synchronization.

The presence of `/dev/video*` does not establish functional hardware decoding.

### Community references

- [Linux-sunxi Cedrus](https://linux-sunxi.org/Sunxi-Cedrus)
- [Linux media subsystem](https://docs.kernel.org/userspace-api/media/)
- [LibreELEC](https://github.com/LibreELEC/LibreELEC.tv)
- [FFmpeg](https://github.com/FFmpeg/FFmpeg)
- [GStreamer](https://gstreamer.freedesktop.org/)

LibreELEC is particularly useful as a comparative environment for multimedia support.

---

## Display Engine

The Allwinner Display Engine handles composition, scaling, color conversion and framebuffer presentation. It is independent of the Mali rendering engine.

| Feature | Silicon capability reference |
|---|---|
| Display engine | DE3.0 |
| HDMI | HDMI 2.0a |
| HDMI resolution | 4K / 60 Hz |
| Color depth | 8-bit / 10-bit |
| HDR | Hardware capability |
| HDMI CEC | Integrated |
| HDCP | 1.4 / 2.2 capability |
| RGB LCD | 1080p / 60 Hz |
| Analog video | PAL / NTSC |

### Linux integration

```text
Userspace framebuffer / Video buffers
                |
                v
             DRM/KMS
                |
                v
       Display Engine 3.0
                |
                v
        Timing controller
                |
                v
            HDMI PHY
                |
                v
             Display
```

Research includes:

- Sun4i DRM.
- Hardware composition.
- Display planes.
- EDID.
- HDMI PHY initialization.
- HDMI audio.
- Color formats.
- Buffer sharing.
- Video scaling.
- Additional display interface feasibility.

The RGB LCD capabilities documented at SoC level are not necessarily routed on the TV box.

---

## Integrated I/O Complex

The H6 does not use a discrete southbridge in the traditional x86 sense.

Equivalent peripheral functions are integrated directly into the SoC and connected through its internal bus fabric.

### High-speed interfaces

| Controller | Silicon capability |
|---|---|
| USB 3.0 Host | 5 Gbit/s |
| USB 2.0 Host | 480 Mbit/s |
| USB 2.0 OTG | 480 Mbit/s |
| PCI Express | Gen2 x1 |
| Ethernet MAC | 10/100/1000 Mbit/s |
| SDIO | 3.0 |
| eMMC | 5.1 |
| SD | 3.0 |
| NAND | 8-bit interface |

### Peripheral interfaces

| Controller | Quantity / Function |
|---|---|
| UART | 5 controllers |
| SPI | 2 controllers |
| TWI | 4 controllers |
| TSC | 4 transport stream controllers |
| I2S / PCM | 2 controllers |
| GPIO | Multiplexed banks |
| PWM | Signal generation |
| CIR | Infrared interface |
| CSI | Parallel camera interface |
| LRADC | Analog input |
| DMIC | Digital microphones |
| OWA | Digital audio |
| SCR | Smart card interfaces |
| One Wire | Peripheral communication |

### PCIe limitations

The H6 PCIe controller has documented address-mapping limitations, including a restricted CPU-visible PCIe window.

These limitations complicate conventional Linux driver integration. PCIe-based expansion, NVMe and external accelerators are therefore exploratory research rather than usable out-of-the-box features.

USB 3.0 provides a more realistic expansion path for:

- External SSDs.
- Additional network interfaces.
- USB peripherals.
- Wireless adapters.
- Data acquisition devices.

### System management

| Subsystem | Function |
|---|---|
| CCU | Clock and reset management |
| PRCM | Power and low-power management |
| GIC | Interrupt routing |
| DMA | Direct memory access |
| IOMMU | Peripheral address translation |
| THS | Thermal monitoring |
| RTC | Timekeeping |
| Watchdog | System recovery |
| Spinlock | Hardware synchronization |
| PIO | Main pin controller |
| R_PIO | Always-on pin controller |

---

## AC200 Companion Chip

The AC200 is a companion chip associated with the Allwinner H6 package and its integrated Ethernet implementation.

On the Tanix TX6 reference design, the Ethernet connector uses the AC200 PHY to provide Fast Ethernet.

```mermaid
flowchart LR
    H6["H6 Ethernet MAC"]
    RMII["RMII"]
    AC["AC200 Ethernet PHY"]
    RJ["RJ45 / 100 Mbps"]
    I2C["I2C3"]
    PWM["PWM1 / 24 MHz"]
    SID["SID calibration"]

    H6 --- RMII --- AC --- RJ
    I2C --> AC
    PWM --> AC
    SID -.-> AC
```

Although the H6 contains a Gigabit Ethernet MAC, the reference board's physical Ethernet implementation is limited to 100 Mbps.

### Historical community implementation

The ktkd Linux 5.7 research includes an AC200 Ethernet implementation for H6 TV boxes.

This provides a valuable historical reference for:

- AC200 initialization.
- Clock configuration.
- PHY integration.
- Device Tree bindings.
- Ethernet controller dependencies.

### Recent upstream development

The November 15, 2026 patch series attributed to Jernej Skrabec describes AC200 Device Tree support for the H6, Tanix TX6 and TX6 mini:

- AC200 on I2C3.
- A 24 MHz reference clock derived from PWM1.
- RMII pin configuration.
- PHY calibration data obtained from SID.
- Board-level Ethernet activation.

The linked maintainer discussion and commits identify the development branch `sunxi/dt-for-7.5`. Verify their actual ancestry and release inclusion before selecting a kernel.

Relevant references:

- [AC200 companion chip description](https://git.kernel.org/sunxi/linux/c/16272a829005)
- [Enable Ethernet on Tanix boards](https://git.kernel.org/sunxi/linux/c/836398c4e1f2)
- [Original patch series](https://lists.openwall.net/linux-kernel/2026/11/15/1056)
- [Maintainer acceptance](https://lists.openwall.net/linux-kernel/2026/11/16/2782)

Acceptance into a development branch does not establish availability in the currently installed Armbian kernel.

The selected kernel must be checked for both the AC200 drivers and the associated Device Tree changes.

---

## Power Management

The H6 power architecture is critical to boot stability, DRAM operation, frequency scaling and thermal behavior.

### Reference power topology

The Tanix common Device Tree describes a fixed regulator shared by the CPU and GPU.

```mermaid
flowchart TD
    VIN["External power supply"]
    REG["Board power circuitry"]
    CORE["Fixed 1.135 V reference rail"]
    IO18["1.8 V domain"]
    IO33["3.3 V domain"]
    DRAM["DRAM power supply"]
    CPU["Cortex-A53"]
    GPU["Mali-T720"]
    PC["GPIO bank PC"]
    PG["GPIO bank PG"]
    PD["GPIO bank PD"]

    VIN --> REG
    REG --> CORE
    REG --> IO18
    REG --> IO33
    REG --> DRAM

    CORE --> CPU
    CORE --> GPU
    IO18 --> PC
    IO18 --> PG
    IO33 --> PD
```

| Domain | Reference voltage |
|---|---:|
| CPU / GPU | 1.135 V |
| I/O | 1.8 V |
| I/O | 3.3 V |
| GPIO bank PC | 1.8 V |
| GPIO bank PG | 1.8 V |
| GPIO bank PD | 3.3 V |
| DRAM | Physical identification required |

### PMIC versus discrete regulators

Not every H6 board implements power management through the same PMIC architecture.

Other Allwinner platforms use programmable PMIC families, including AXP devices. Their presence cannot be assumed on the Tanix reference PCB.

The physical research must identify:

- Switching regulator ICs.
- Inductors.
- Feedback resistor networks.
- Power MOSFETs.
- Enable signals.
- Input and output voltage rails.
- Fixed versus programmable supplies.
- Power sequencing.
- CPU and GPU supply dependencies.
- DRAM voltage requirements.

### Device Tree interpretation

The fixed-regulator declaration describes an electrical supply constraint from Linux's perspective. It does not identify the physical regulator IC or prove that a particular PMIC is installed.

### Linux enumeration

```bash
ls /sys/class/regulator/

cat /sys/kernel/debug/regulator/regulator_summary
```

The second command requires the appropriate kernel debugging interface and permissions.

The electrical investigation remains non-destructive until the actual component references and voltage domains have been established. Reference voltages are not instructions to apply those voltages to the board.

---

## DRAM Architecture

The H6 integrates a 32-bit DRAM controller supporting multiple memory technologies.

| Memory type | Silicon capability reference |
|---|---|
| DDR3 | Supported |
| DDR3L | Supported |
| DDR4 | Supported |
| LPDDR2 | Supported |
| LPDDR3 | Supported |

### Reference U-Boot configuration

The Tanix TX6 U-Boot configuration uses:

```config
CONFIG_SUNXI_DRAM_H6_DDR3_1333=y
CONFIG_DRAM_CLK=648
CONFIG_DEFAULT_DEVICE_TREE="sun50i-h6-tanix-tx6"
```

Source: [U-Boot 2025.01 — Tanix TX6 defconfig](https://sources.debian.org/src/u-boot/2025.01-3/configs/tanix_tx6_defconfig/)

The 648 MHz configuration corresponds to an effective DDR transfer rate of approximately 1296 MT/s. For a 32-bit bus, the corresponding theoretical peak bandwidth is approximately 5.18 GB/s, before controller overhead and workload contention.

### DRAM initialization

```text
BootROM
   |
   v
SPL
   |
   +-- DRAM type
   +-- Clock configuration
   +-- Timing parameters
   +-- Memory controller setup
   +-- Rank and width detection
   |
   v
Available DRAM
   |
   v
U-Boot / Linux
```

Memory initialization occurs before the Linux kernel. An incompatible SPL DRAM configuration cannot be corrected by replacing the Linux DTB alone.

### Community findings

The 2019 LibreELEC discussion documents early difficulties adapting U-Boot to DDR3-based TX6 hardware. The technical teardown also identifies eight Samsung memory devices on one 4 GB TX6 variant.

These findings explain why a board-specific SPL and DRAM configuration matter more than the commercial TV box name.

### Research objectives

- Physical DRAM references.
- Chip density.
- Number of memory devices.
- Memory ranks.
- Data bus width.
- Timing parameters.
- Linux-visible capacity.
- Reserved memory.
- Memory bandwidth.
- CPU/GPU/VPU contention.
- Temperature-dependent stability.

---

## GPIO and Pinmux

Recovering undocumented GPIO interfaces could turn the TV box into a more conventional embedded development platform.

The H6 provides two pin controller domains:

- Main PIO.
- Always-on R_PIO.

### Controller architecture

```mermaid
flowchart TD
    SOC["Allwinner H6"]
    PIO["Main PIO"]
    RPIO["Always-on R_PIO"]
    MAIN["PB / PC / PD / PF / PG / PH"]
    AON["PL / PM"]
    PER["UART / MMC / SPI / TWI / HDMI"]
    LOW["Wireless wake / IR / power control"]

    SOC --> PIO --> MAIN --> PER
    SOC --> RPIO --> AON --> LOW
```

The availability of a pin depends on:

1. Silicon pinmux capabilities.
2. PCB routing.
3. Electrical voltage domain.
4. Bootloader configuration.
5. Active Device Tree.
6. Kernel ownership.
7. Connected hardware.

### Reconstructed reference GPIO map

| GPIO | Function | Research source |
|---|---|---|
| PH0 | UART0 TX | Mainline pinctrl |
| PH1 | UART0 RX | Mainline pinctrl |
| PH2 | HDMI DDC enable | Tanix DTS |
| PH5 | FD650 clock | 2021 DT patch |
| PH6 | FD650 data | 2021 DT patch |
| PF0-PF5 | SD/MMC interface | H6 pinctrl |
| PF6 | MicroSD card detection | Tanix DTS |
| PG0-PG5 | SDIO interface | H6 DTSI |
| PG6 / PG7 | UART1 | H6 DTSI |
| PM1 | Bluetooth host wake | TX6 DTS |
| PM2 | Bluetooth device wake | TX6 DTS |
| PM3 | Wi-Fi reset | Tanix DTSI |
| PM4 | Bluetooth enable | TX6 DTS |
| PC bank | eMMC-related signals | H6 pinctrl |
| PD bank | Peripheral functions | H6 pinctrl |

This is a logical GPIO map reconstructed from existing community work and upstream source code. It does not yet identify every physical test pad on the development PCB.

### Historical vendor FEX

The Linux-sunxi board repository contains the original Tanix TX6-style FEX configuration.

[View the Tanix TX6 FEX](https://github.com/linux-sunxi/sunxi-boards/blob/master/sys_config/h6/tanix_tx6.fex)

The FEX provides historical information about:

- UART routing.
- MMC interfaces.
- Display GPIOs.
- Wireless power sequencing.
- Peripheral pin assignments.
- Vendor BSP initialization.

FEX declarations are compared with the upstream DTS and the running Linux pin controller configuration.

### Existing runtime pinmux capture

A community investigation published on milaw.biz includes a runtime pinctrl inventory from a TX6 environment.

[Original TX6 pinctrl investigation](https://milaw.biz/wiki/doku.php?id=libreelec:tanix_tx6)

Selected observations from that capture:

| GPIO | Runtime assignment |
|---|---|
| PC4-PC8 | MMC2 storage controller |
| PF4-PF5 | MMC0 |
| PF6 | GPIO consumer |
| PH0-PH1 | Serial controller |
| PH2 | GPIO consumer |
| PH5-PH6 | Unclaimed in that configuration |
| PG0-PG7 | Unclaimed in that configuration |

The results demonstrate how Linux runtime inspection can complement schematic and Device Tree research.

An unclaimed GPIO is not necessarily electrically free. It may still be connected to an undocumented peripheral.

### GPIO numbering

For the main Allwinner GPIO controller, the traditional bank-based numbering can be represented as:

```text
pin_index = bank_index * 32 + pin_number
```

Examples:

| Pin | Reference pin index |
|---|---:|
| PF6 | 166 |
| PG0 | 192 |
| PH0 | 224 |
| PH1 | 225 |
| PH5 | 229 |
| PH6 | 230 |

These values must not be treated as globally stable libgpiod line numbers. GPIO chip identifiers and offsets must be obtained from the running kernel.

### Linux GPIO character device

Modern GPIO development uses the character-device API and libgpiod rather than the deprecated GPIO sysfs API.

```bash
gpiodetect

gpioinfo

ls -l /dev/gpiochip*
```

### Pinmux inspection

```bash
cat /sys/kernel/debug/gpio
```

```bash
find /sys/kernel/debug/pinctrl \
    -name pinmux-pins \
    -exec cat {} \;
```

```bash
find /sys/kernel/debug/pinctrl \
    -name pinconf-pins \
    -exec cat {} \;
```

### Pinmux research workflow

```mermaid
flowchart TD
    A["H6 datasheet and pinctrl source"]
    B["Vendor FEX / Android DTB"]
    C["Upstream DTS / DTSI"]
    D["Active Linux Device Tree"]
    E["Runtime pinmux enumeration"]
    F["PCB trace mapping"]
    G["Electrical measurements"]
    H["Validated GPIO map"]

    A --> C
    B --> C
    C --> D --> E --> F --> G --> H
```

The initial investigation is passive.

GPIO lines are not indiscriminately toggled, particularly when they may control regulators, storage or wireless power sequencing.

---

## UART Reverse Engineering

Serial access is essential for investigating early boot and undocumented ARM hardware.

### Community discovery — June 2019

In the LibreELEC TX6 discussion, ukmark62 documented successful UART access after identifying the serial connection on a five-hole PCB footprint.

The discovery followed an initial incorrect TX assignment that prevented readable serial output.

[Original UART investigation](https://forum.libreelec.tv/thread/17636-tanix-tx6/?pageNo=2)

### Reported reference footprint

The following diagram reconstructs the orientation described in the original forum post; it is not a board-specific wiring diagram.

```text
Reference photograph orientation

+----------------------------------------+
|                                        |
|             Tanix TX6 PCB              |
|                                        |
|              H6 / DRAM                 |
|                                        |
|                         +------------+ |
|                         | o o o o o  | |
|                         +------------+ |
+----------------------------------------+

Reported footprint order:

        1     2     3     4     5
        o     o     o     o     o
        |                 |     |
        RX                GND   TX
```

Pins 2 and 3 were not used in that investigation. Their functions remain unspecified.

This ordering is specific to the photographed PCB orientation and must not be applied blindly to another revision. Check the original photograph and establish signal identity independently before connecting anything.

### Reference UART configuration

```text
Controller : UART0
TX         : PH0
RX         : PH1
Speed      : 115200 baud
Data bits  : 8
Parity     : None
Stop bits  : 1
Flow ctrl  : None
```

### Serial debugging workflow

```mermaid
flowchart LR
    PCB["PCB test pads"]
    LA["Passive logic analysis"]
    UART["USB-TTL / Bus Pirate"]
    HOST["Linux workstation"]
    LOG["Boot logs"]

    PCB --> LA
    PCB --> UART --> HOST --> LOG
```

### Research equipment

- USB-to-TTL adapter.
- Bus Pirate.
- Logic analyzer.
- Digital multimeter.
- Oscilloscope.
- Microscope.

The actual logic voltage must be measured before connecting an adapter. Initial serial acquisitions are receive-only, with adapter VCC disconnected.

### Boot investigation objectives

- SPL initialization.
- DRAM detection.
- U-Boot version.
- MMC enumeration.
- Boot media selection.
- Device Tree loading.
- Early kernel initialization.
- Driver probe errors.
- Cold boot failures.
- Kernel panics.

---

## FD650 Front Panel Display

[![TX6 front-panel display](https://www.kirich.blog/uploads/posts/2019-01/1548067039_19img_0660-kopiya.jpg)](https://www.kirich.blog/en/reviews/tv-boxes/695-tanix-tx6-tv-box-another-option-based-on-the-allwinner-h6.html)

*Figure 4 — Original TX6 seven-segment display. Source: Kirich technical teardown.*

One of the most useful hardware reuse opportunities is the original front-panel LED display.

### Community reverse engineering

In November 2021, Jernej Skrabec documented the FD650 display controller and its GPIO-driven communication bus.

The original patch exposes the display bus using Linux's `i2c-gpio` driver.

[Original FD650 Device Tree patch](https://lists.infradead.org/pipermail/linux-arm-kernel/2021-November/697777.html)

### Reference interface

| Signal | GPIO |
|---|---|
| SCL | PH5 |
| SDA | PH6 |
| Display controller | FD650 |
| Reference address | 0x24 |
| Bus implementation | i2c-gpio |
| GPIO mode | Open drain |
| Reference timing | 5 µs delay |

### Display communication architecture

```mermaid
flowchart LR
    H6["Allwinner H6"]
    GPIO["GPIO controller"]
    SCL["PH5 / SCL"]
    SDA["PH6 / SDA"]
    FD["FD650"]
    LED["4-digit LED display"]

    H6 --> GPIO
    GPIO --- SCL --- FD
    GPIO --- SDA --- FD
    FD --> LED
```

### TM16xx display driver

Jean-François Lessard subsequently developed a Linux driver for TM16xx-compatible auxiliary displays, including FD650-based implementations.

The project contains a dedicated H6/TX6 Device Tree overlay with:

- GPIO-driven I2C configuration.
- FD650-compatible device definition.
- Four-digit mapping.
- Seven-segment mapping.
- Colon LED definition.

Resources:

- [tm16xx-display](https://github.com/jefflessard/tm16xx-display)
- [TX6-specific overlay](https://github.com/jefflessard/tm16xx-display/blob/main/devices/tanix-tx6-allwinner-h6.dtso)
- [Linux auxdisplay patch series](https://patchew.org/linux/20250628161850.38865-1-jefflessard3%40gmail.com/20250628161850.38865-8-jefflessard3%40gmail.com/)

### Reference display mapping

The community overlay associates the four logical digits with hardware grid indices in reverse order.

| Logical digit | Hardware grid |
|---|---:|
| Digit 0 | 4 |
| Digit 1 | 3 |
| Digit 2 | 2 |
| Digit 3 | 1 |

The reference colon LED is associated with grid 1, segment 7.

### Seven-segment representation

```text
        A
      -----
     |     |
   F |     | B
     |  G  |
      -----
     |     |
   E |     | C
     |     |
      -----
        D
```

The actual controller mapping is handled by the board-specific overlay.

### Repurposing the display

The display could become a compact system health interface.

```text
+-------------------------------+
| CPU / Memory / Thermal state  |
|                               |
|            48.5               |
|                               |
|       Front LED Display       |
+-------------------------------+
```

Illustrative output, not a measured temperature.

Potential display modes:

| Display | Meaning |
|---|---|
| `48.5` | CPU temperature |
| `LOAD` | CPU load mode |
| `UP` | System running |
| `NET` | Network status |
| `FAIL` | Service failure |
| `HOT` | Thermal warning |
| `BOOT` | Boot progress |

### Proposed integration

```mermaid
flowchart TD
    SYS["Linux system metrics"]
    TH["Thermal sysfs"]
    CPU["CPU statistics"]
    MEM["Memory statistics"]
    SVC["Service health"]
    AGENT["Display monitoring daemon"]
    DRV["TM16xx / FD650"]
    LED["Front panel"]

    TH --> SYS
    CPU --> SYS
    MEM --> SYS
    SVC --> SYS
    SYS --> AGENT --> DRV --> LED
```

The original display becomes a useful embedded monitoring interface without adding another external screen.

The existing overlay must be compared with the active Device Tree to avoid duplicate GPIO consumers.

---

## Hardware Expansion

The GPIO research opens several possibilities for extending the platform beyond its original multimedia function.

| Interface | Potential extension |
|---|---|
| GPIO | LEDs and buttons |
| PWM | Fan control |
| I2C | Sensors and OLED displays |
| SPI | TFT display modules |
| UART | Microcontrollers |
| ADC | Analog monitoring |
| USB 3.0 | External SSD |
| USB | Additional network adapter |
| I2S | External audio |
| IR | Remote-control interface |

Candidate peripheral modules:

- SSD1306 OLED.
- ST7789 SPI TFT.
- INA219 power monitor.
- Temperature and humidity sensors.
- GPIO expanders.
- ESP32 communication interfaces.
- External watchdog.
- Cooling fan controller.

These extensions depend on accessible physical signals, compatible voltage levels and available pinmux functions.

A GPIO-controlled fan also requires an appropriate driver circuit and independent power considerations.

---

## Linux-sunxi

The project builds upon the Linux-sunxi ecosystem, which provides open-source support and technical documentation for Allwinner SoCs.

### Software architecture

```mermaid
flowchart TD
    APP["Linux applications"]
    USER["Armbian userspace"]
    LIB["Mesa / V4L2 / libgpiod / ALSA"]
    KERN["Mainline Linux"]
    DRV["Linux-sunxi drivers"]
    DT["Device Tree"]
    UBOOT["U-Boot / TF-A"]
    SPL["SPL"]
    HW["Allwinner H6"]

    APP --> USER --> LIB --> KERN
    KERN --> DRV
    KERN --> DT
    DRV --> HW
    UBOOT --> KERN
    SPL --> UBOOT
    HW --> SPL
```

### Community scope

Linux-sunxi provides the foundation for investigating:

- BootROM.
- FEL.
- DRAM controller initialization.
- Clock control.
- Reset management.
- Pinctrl.
- Device Tree.
- MMC.
- Thermal management.
- DMA.
- Ethernet.
- Display Engine.
- Video Engine.
- Crypto Engine.
- GPIO.
- Power management.

Resources:

- [Linux-sunxi community](https://linux-sunxi.org/)
- [Allwinner H6](https://linux-sunxi.org/H6)
- [H6 memory map](https://linux-sunxi.org/H6/Memory_map)
- [Sunxi Tools](https://github.com/linux-sunxi/sunxi-tools)
- [Historical board configurations](https://github.com/linux-sunxi/sunxi-boards)

---

## Boot Chain Engineering

The initial Armbian installation establishes the starting point for further board support development.

### Reference boot architecture

```mermaid
flowchart TD
    ROM["Allwinner BootROM"]
    SPL["SPL"]
    DRAM["DRAM initialization"]
    TF["Trusted Firmware-A / BL31"]
    UB["U-Boot proper"]
    DT["Device Tree"]
    K["Linux kernel"]
    FS["Root filesystem"]
    OS["Armbian userspace"]

    ROM --> SPL --> DRAM --> TF --> UB
    UB --> DT
    UB --> K
    DT --> K
    K --> FS --> OS
```

### U-Boot board reference

```text
Platform : sunxi
SoC      : sun50i-h6
Defconfig: tanix_tx6_defconfig
DTB      : sun50i-h6-tanix-tx6.dtb
```

### Community history

Early TX6 Linux development encountered board-specific DRAM initialization and boot compatibility difficulties.

The LibreELEC discussion documents collaboration on UART debugging and U-Boot adaptation.

Subsequent U-Boot work established a dedicated Tanix TX6 board configuration.

Sources:

- [2019 LibreELEC development thread](https://forum.libreelec.tv/thread/17636-tanix-tx6/)
- [U-Boot Tanix TX6 patch discussion](https://www.mail-archive.com/u-boot@lists.denx.de/msg393478.html)
- [U-Boot sunxi documentation](https://docs.u-boot.org/en/latest/board/allwinner/sunxi.html)

### Investigation scope

- Boot media initialization.
- DDR3 configuration.
- SPL behavior.
- Trusted Firmware-A.
- U-Boot environment.
- DTB selection.
- Cold boot and warm reboot.
- SD and eMMC compatibility.
- Kernel initialization.
- Root filesystem discovery.
- Recovery mechanisms.

The working Armbian installation is preserved while the active boot chain and historical patches are consolidated.

---

## Device Tree Engineering

The Linux Device Tree describes the board architecture and its hardware dependencies.

### Source tree

```text
arch/arm64/boot/dts/allwinner/
|
+-- sun50i-h6.dtsi
+-- sun50i-h6-cpu-opp.dtsi
+-- sun50i-h6-tanix.dtsi
+-- sun50i-h6-tanix-tx6.dts
```

### Board compatibility

```dts
compatible = "oranth,tanix-tx6",
             "allwinner,sun50i-h6";
```

### Hardware description layers

| File | Purpose |
|---|---|
| H6 DTSI | SoC hardware blocks |
| CPU OPP DTSI | Operating performance points |
| Tanix DTSI | Shared board circuitry |
| TX6 DTS | Model-specific configuration |

### Investigation

```mermaid
flowchart TD
    V["Vendor Android DTB / FEX"]
    U["Upstream DTS / DTSI"]
    A["Active Linux Device Tree"]
    P["Physical PCB"]
    C["Hardware correlation"]
    D["Board-specific changes"]
    S["Binding validation"]
    T["Hardware qualification"]

    V --> C
    U --> C
    A --> C
    P --> C
    C --> D --> S --> T
```

### Active Device Tree acquisition

```bash
mkdir -p evidence

dtc -I fs -O dts \
    /sys/firmware/devicetree/base \
    > evidence/active-device-tree.dts
```

### Development areas

- Regulators.
- Voltage constraints.
- Clock controllers.
- Reset controllers.
- CPU and GPU OPP.
- Thermal zones.
- Cooling maps.
- GPIO and pinmux.
- MMC.
- SDIO.
- Ethernet.
- Wireless power sequencing.
- USB.
- HDMI.
- GPU.
- VPU.
- FD650.
- Audio.
- DMA.
- Reserved memory.

A board-specific Device Tree must reflect actual hardware rather than the capabilities of an unrelated H6 board.

---

## Kernel Development

The kernel investigation focuses on integrating the different H6 hardware blocks into a maintainable Linux environment.

### Historical Linux 5.7 port

The `ktkd/linux-5.7-h6-mainline` project provides a historical H6 TV box patch collection.

The project targets Linux 5.7-rc6 and documents a set of working subsystems on its reference hardware.

[Historical H6 mainline kernel port](https://github.com/ktkd/linux-5.7-h6-mainline)

| Subsystem | Historical project result |
|---|---|
| SD/MMC | Functional |
| eMMC | Functional |
| AC200 Ethernet | Functional |
| XR819 Wi-Fi | Functional |
| USB / USB 3.0 | Functional |
| I2C | Functional |
| GPIO LEDs | Functional |
| HDMI | Functional |
| CPU DVFS | Functional |
| Thermal sensors | Functional |
| OpenGL ES | Functional |
| IR | Functional |
| S/PDIF | Not qualified |

These results belong to the historical implementation, not the current development board.

The patch collection is used as research material for understanding previous solutions and driver dependencies.

Linux 5.7 is not a suitable maintained production target.

### Mainline subsystem mapping

| Hardware IP | Linux integration |
|---|---|
| Cortex-A53 | ARM64 |
| Mali-T720 | DRM Panfrost |
| Video Engine | Cedrus / Hantro |
| DE3.0 | Sun4i DRM |
| Crypto Engine | Sun8i CE |
| CCU | Sunxi CCU |
| THS | Sunxi thermal |
| GIC | ARM GIC |
| Ethernet | STMMAC / DWMAC |
| AC200 | MFD / Ethernet PHY |
| MMC | Sunxi MMC |
| GPIO | Sunxi Pinctrl |
| UART | DesignWare / 8250 |
| SPI | Sun6i SPI |
| USB 3.0 | DWC3 |
| USB 2.0 | EHCI / OHCI / MUSB |
| DMA | Sun6i DMA |
| SID | NVMEM |
| Audio | ALSA / ASoC |

### Development strategy

- Preserve the existing working kernel.
- Establish its configuration and source version.
- Recover previous local patches.
- Review historical community fixes.
- Identify corresponding upstream commits.
- Evaluate maintained LTS branches.
- Backport only required changes.
- Validate Device Tree bindings.
- Establish reproducible builds.

---

## Thermal Engineering

[![TX6 cooling assembly](https://www.kirich.blog/uploads/posts/2019-01/1548067029_16img_0652-kopiya.jpg)](https://www.kirich.blog/en/reviews/tv-boxes/695-tanix-tx6-tv-box-another-option-based-on-the-allwinner-h6.html)

*Figure 5 — Original cooling implementation. Source: Kirich.*

The original TX6 teardown documents a relatively compact heatsink and a thermal transfer arrangement involving the enclosure.

Such cooling systems may be adequate for intermittent multimedia usage but require qualification for sustained general-purpose computation.

### DVFS architecture

```mermaid
flowchart TD
    LOAD["CPU / GPU workload"]
    GOV["Frequency governor"]
    OPP["Operating performance points"]
    CLK["Clock configuration"]
    REG["Regulator constraints"]
    THS["Thermal sensor"]
    THERM["Linux thermal framework"]
    COOL["Cooling device"]
    FREQ["Effective frequency"]
    PERF["Sustained throughput"]

    LOAD --> GOV --> OPP
    OPP --> CLK
    OPP --> REG
    CLK --> FREQ
    REG --> FREQ
    LOAD --> THS --> THERM --> COOL --> FREQ
    FREQ --> PERF
```

Frequency reductions can result from several mechanisms:

- Thermal throttling.
- Governor behavior.
- OPP restrictions.
- Electrical constraints.
- Workload changes.
- Kernel policy.
- Power supply instability.

They must be correlated with runtime evidence.

### Qualification protocol

```text
Idle baseline
      |
      v
Progressive workload
      |
      v
Temperature sampling
      |
      v
Frequency sampling
      |
      v
Throughput measurement
      |
      v
Cooling state correlation
      |
      v
Cooldown
```

### Passive thermal sampling

```bash
mkdir -p evidence

sh scripts/sample-thermal.sh 300 \
    > evidence/thermal-idle.csv
```

### Benchmark matrix

| Test | CPU | GPU | VPU | Thermal |
|---|---|---|---|---|
| Idle | Monitor | Monitor | Monitor | Baseline |
| CPU load | Active | Idle | Idle | Measure |
| GPU load | Monitor | Active | Idle | Measure |
| Video playback | Monitor | Monitor | Active | Measure |
| Combined load | Active | Active | Active | Measure |
| Recovery | Idle | Idle | Idle | Measure |

Combined workloads are performed only after individual subsystems and safe operating limits have been established.

### Cooling research

- Heatsink dimensions.
- Thermal interface material.
- Enclosure airflow.
- Passive cooling.
- Active cooling.
- External PWM fan control.
- Power consumption.
- Frequency stability.

The objective is sustained performance within safe electrical and thermal conditions.

Thermal protections remain enabled.

---

## Hardware Security

The H6 integrates dedicated security-related hardware that can potentially be leveraged by the Linux stack.

| Component | Function |
|---|---|
| TrustZone | Secure / non-secure execution |
| BootROM | Initial boot stage |
| Secure Boot | Boot integrity capability |
| SID / eFuse | Silicon identification |
| Crypto Engine | Hardware cryptographic acceleration |
| IOMMU | Peripheral memory access management |

### Research areas

- Trust chain architecture.
- Trusted Firmware-A.
- Secure monitor.
- TEE implementation, where present.
- Firmware integrity.
- Linux Crypto API.
- Hardware AES acceleration.
- Hash acceleration.
- Random number generation.
- DMA isolation.
- Kernel security boundaries.

Hardware security capabilities do not imply that the vendor firmware enables or configures them correctly.

### Crypto engine qualification

```bash
cat /proc/crypto
```

```bash
openssl speed -evp aes-128-cbc
```

These commands provide initial information about exposed algorithms and software-visible performance.

Hardware acceleration requires separate confirmation of the selected implementation and kernel driver. Potential applications include VPN workloads, encrypted storage and lightweight network security appliances.

For Android firmware reverse engineering, malware analysis, C2 detection, and the security laboratory, see the dedicated [cyber-research branch](https://github.com/nad-c/x96-allwinner/tree/cyber-research).

---

## Research Toolchain

| Tool | Purpose |
|---|---|
| Readelf | ELF inspection |
| Sunxi Tools | SoC identification / FEL |
| U-Boot | Bootloader engineering |
| DTC | Device Tree analysis |
| libgpiod | GPIO enumeration |
| Bus Pirate | Hardware interfaces |
| Logic analyzer | Digital signal acquisition |
| Oscilloscope | Electrical signal analysis |
| FFmpeg | Multimedia testing |
| GStreamer | Multimedia pipelines |
| V4L2 Utils | Video subsystem |
| Mesa Utils | GPU qualification |
| Memtester | DRAM stability |
| Stress-ng | Controlled workloads |
| Fio | Storage testing |
| Iperf3 | Network testing |
| Perf | Performance analysis |
| Ftrace | Kernel tracing |
| OpenSSL | Crypto qualification |

The toolchain is selected according to each research track rather than installed indiscriminately. Ghidra, JADX, APKTool, Binwalk, ADB, Wireshark, Zeek and YARA are documented in the cyber branch.

---

## Community Contributions

This project builds on years of work carried out by the Linux-sunxi, Armbian, LibreELEC, U-Boot and Mesa communities.

### Research timeline

| Date | Contribution | Relevance |
|---|---|---|
| 2019 | Kirich technical teardown | PCB, DRAM, cooling and display |
| June 2019 | ukmark62 / LibreELEC | UART access and boot logs |
| August 2019 | Jernej Skrabec | Initial TX6 Linux board support |
| 2020 | ktkd | H6 Linux 5.7 kernel patches |
| 2021 | U-Boot contributors | TX6-specific board configuration |
| November 2021 | Jernej Skrabec | FD650 GPIO bus description |
| 2025 | Jean-François Lessard | TM16xx display driver development |
| November 2026 | Jernej Skrabec | AC200 Device Tree integration reference |
| November 2026 | Chen-Yu Tsai | AC200 DT patch acceptance reference |

### Research integration

| Community work | Integration strategy |
|---|---|
| PCB teardown | Compare component markings |
| UART discovery | Validate debug pad locations |
| Vendor FEX | Reconstruct historical pin assignments |
| Linux mainline DTS | Establish hardware reference |
| U-Boot defconfig | Compare SPL / DRAM parameters |
| Linux 5.7 patches | Review historical driver solutions |
| Panfrost | Qualify GPU acceleration |
| Cedrus / Hantro | Qualify hardware decoding |
| TM16xx overlay | Recover the front display |
| AC200 patches | Track maintained kernel support |
| Runtime pinctrl capture | Compare GPIO ownership |

Historical fixes are valuable research artifacts, but they are not automatically compatible with current kernel versions.

External code remains subject to its original license and contributor attribution.

---

## Hardware Repurposing

The long-term objective is to transform the TV box into a useful Linux computing node.

| Workload | Main hardware dependency |
|---|---|
| Linux microserver | CPU / RAM / storage |
| Lightweight desktop | GPU / display |
| DNS filtering | Network |
| Git server | Storage |
| Network monitoring | Ethernet / USB |
| VPN gateway | CPU / Crypto Engine |
| Security lab node | Linux / networking |
| IoT gateway | GPIO / UART / I2C |
| Edge computing | CPU / memory |
| Hardware monitoring | GPIO / FD650 |
| Lightweight containers | RAM / kernel |
| Multimedia player | VPU / DE3 |
| Video processing | Hardware codecs |
| Low-cost SBC alternative | Overall stability |

### Example headless configuration

```mermaid
flowchart LR
    TV["Allwinner H6 Linux node"]
    SSD["USB 3.0 SSD"]
    LAN["Isolated network"]
    DISP["FD650 status display"]
    FAN["Cooling controller"]
    SVC["Linux services"]

    SSD --- TV
    LAN --- TV
    TV --> DISP
    TV --> FAN
    TV --> SVC
```

The example represents a proposed configuration.

Its feasibility depends on hardware qualification, especially power delivery, cooling and GPIO accessibility.

---

## Getting Started

The existing Armbian environment is the starting point.

No additional flash is required for initial qualification.

### System collection

```bash
sh scripts/collect-linux.sh
```

### Create a local evidence directory

```bash
mkdir -p evidence
```

### Kernel and distribution

```bash
uname -a
cat /etc/armbian-release
cat /proc/cpuinfo
free -h
lsblk
lsusb
lsmod
```

### Boot configuration

```bash
cat /boot/armbianEnv.txt 2>/dev/null

findmnt /
```

### Device Tree identification

```bash
tr '\0' '\n' \
    < /sys/firmware/devicetree/base/compatible

cat /sys/firmware/devicetree/base/model
```

### GPIO enumeration

```bash
gpiodetect
gpioinfo
```

### Thermal monitoring

```bash
sh scripts/sample-thermal.sh 300 \
    > evidence/thermal-idle.csv
```

### CPU frequency

```bash
for policy in /sys/devices/system/cpu/cpufreq/policy*; do
    echo "$policy"
    cat "$policy/scaling_cur_freq"
    cat "$policy/scaling_available_frequencies" 2>/dev/null
done
```

### Graphics and multimedia

```bash
ls -l /dev/dri
glxinfo -B
eglinfo
v4l2-ctl --list-devices
media-ctl -p
```

### Regulator inventory

```bash
ls /sys/class/regulator/
```

Some commands require optional packages, debugging interfaces or elevated privileges.

The current collectors require physical target validation.

---

## Repository Structure

### Current repository

```text
x96-allwinner/
|
+-- README.md
+-- .gitignore
|
+-- docs/
|   +-- hardware-qualification.md
|   +-- sunxi-boot-kernel-dt.md
|   +-- target-h6-tanix-tx6.md
|
+-- scripts/
    +-- collect-linux.sh
    +-- sample-thermal.sh
```

### Planned research organization

```text
x96-allwinner/
|
+-- docs/
|   +-- hardware/
|   |   +-- pcb-revisions.md
|   |   +-- soc-architecture.md
|   |   +-- pmic-regulators.md
|   |   +-- dram.md
|   |   +-- gpio-map.md
|   |   +-- uart.md
|   |   +-- fd650.md
|   |
|   +-- linux/
|   |   +-- boot-chain.md
|   |   +-- u-boot.md
|   |   +-- device-tree.md
|   |   +-- kernel.md
|   |   +-- ac200.md
|   |   +-- gpu.md
|   |   +-- vpu.md
|   |
|   +-- performance/
|   |   +-- thermal.md
|   |   +-- dvfs.md
|   |   +-- benchmarks.md
|   |
|   +-- community/
|       +-- upstream-research.md
|       +-- references.md
|
+-- patches/
|   +-- u-boot/
|   +-- kernel/
|   +-- device-tree/
|
+-- overlays/
|   +-- display/
|   +-- gpio/
|
+-- scripts/
|   +-- hardware/
|   +-- benchmarks/
|   +-- monitoring/
|
+-- assets/
|   +-- pcb/
|   +-- diagrams/
|   +-- captures/
|
+-- evidence/                # Local only
|
+-- README.md
+-- CHANGELOG.md
+-- THIRD_PARTY.md
+-- .gitignore
```

The planned directories are not presented as existing implementations. Security documentation and tools are organized separately in `cyber-research`.

Third-party photographs and source code require appropriate license review before being copied into the repository.

---

## Roadmap

### Platform baseline

- [x] Allwinner H6 target selected.
- [x] Tanix TX6 reference identified.
- [x] Initial Armbian installation.
- [x] U-Boot board configuration identified.
- [x] Upstream Device Tree references.
- [ ] Active kernel and bootloader baseline.
- [ ] Previous boot experiment consolidation.
- [ ] Historical patch recovery.

### Hardware research

- [x] Community PCB photographs identified.
- [x] Reference DRAM configuration identified.
- [x] Reference CPU/GPU regulator topology identified.
- [x] Community teardown reference identified.
- [ ] Physical PCB revision confirmation.
- [ ] Complete component inventory.
- [ ] Physical PMIC/regulator identification.
- [ ] DRAM chip identification.
- [ ] Power rail mapping.

### GPIO and debug

- [x] Historical FEX reference identified.
- [x] Upstream GPIO assignments identified.
- [x] Community UART footprint identified.
- [x] Runtime community pinmux capture identified.
- [x] FD650 display bus identified.
- [x] TX6-specific display overlay identified.
- [ ] Active GPIO inventory.
- [ ] Physical test-pad mapping.
- [ ] Electrical domain validation.
- [ ] UART capture.
- [ ] Front-display integration.
- [ ] Hardware expansion qualification.

### Kernel and acceleration

- [x] Historical Linux 5.7 research identified.
- [x] AC200 upstream development identified.
- [x] Panfrost capabilities documented.
- [x] VPU driver candidates identified.
- [ ] Current AC200 support qualification.
- [ ] GPU rendering qualification.
- [ ] Hardware decoding qualification.
- [ ] Hardware encoding investigation.
- [ ] Crypto Engine qualification.
- [ ] Maintained kernel build.

### Performance

- [ ] CPU benchmarking.
- [ ] Memory stability.
- [ ] Storage performance.
- [ ] Network throughput.
- [ ] Thermal baseline.
- [ ] DVFS analysis.
- [ ] Sustained CPU workload.
- [ ] GPU benchmark.
- [ ] VPU benchmark.
- [ ] Power consumption.
- [ ] Cooling optimization.
- [ ] Endurance testing.

### Security

The firmware acquisition, fingerprinting, partition inventory, static/dynamic analysis, network behavior, persistence analysis, attack surface assessment and findings roadmap is maintained in [cyber-research](https://github.com/nad-c/x96-allwinner/blob/cyber-research/docs/firmware-security-research.md).

### Hardware reuse

- [ ] Headless server.
- [ ] Lightweight desktop.
- [ ] Network monitoring node.
- [ ] Embedded GPIO experiments.
- [ ] Front-panel monitoring.
- [ ] IoT gateway.
- [ ] Multimedia acceleration.
- [ ] Reproducible deployment.

---

## Existing Documentation

- [Hardware Qualification](docs/hardware-qualification.md)
- [Sunxi Boot, Kernel & Device Tree](docs/sunxi-boot-kernel-dt.md)
- [Allwinner H6 / Tanix TX6](docs/target-h6-tanix-tx6.md)
- [Linux System Collector](scripts/collect-linux.sh)
- [Thermal and DVFS Collector](scripts/sample-thermal.sh)

---

## Technical References

### Allwinner documentation

- [H6 V200 Datasheet Rev. 1.1](https://files.pine64.org/doc/datasheet/pine-h64/Allwinner_H6%20V200_Datasheet_V1.1.pdf)
- [H6 User Manual](https://linux-sunxi.org/images/4/46/Allwinner_H6_V200_User_Manual_V1.1.pdf)
- [H6 Memory Map](https://linux-sunxi.org/H6/Memory_map)

### PCB and hardware

- [Kirich technical teardown](https://www.kirich.blog/en/reviews/tv-boxes/695-tanix-tx6-tv-box-another-option-based-on-the-allwinner-h6.html)
- [Armbian PCB photographs](https://forum.armbian.com/topic/12162-single-armbian-image-for-rk-aml-aw-aarch64-armv8/page/32/)
- [ZNDS TX6 teardown](https://www.znds.com/tv-1219180-1-1.html)

### Linux-sunxi

- [Linux-sunxi](https://linux-sunxi.org/)
- [Allwinner H6](https://linux-sunxi.org/H6)
- [Sunxi Tools](https://github.com/linux-sunxi/sunxi-tools)
- [Historical TX6 FEX](https://github.com/linux-sunxi/sunxi-boards/blob/master/sys_config/h6/tanix_tx6.fex)

### Bootloader and kernel

- [Linux kernel](https://github.com/torvalds/linux)
- [Kernel releases](https://www.kernel.org/)
- [U-Boot](https://github.com/u-boot/u-boot)
- [Trusted Firmware-A](https://github.com/ARM-software/arm-trusted-firmware)
- [Armbian](https://github.com/armbian/build)
- [Historical H6 kernel patches](https://github.com/ktkd/linux-5.7-h6-mainline)

### GPIO and Device Tree

- [H6 pinctrl driver](https://github.com/torvalds/linux/blob/master/drivers/pinctrl/sunxi/pinctrl-sun50i-h6.c)
- [H6 always-on pinctrl](https://github.com/torvalds/linux/blob/master/drivers/pinctrl/sunxi/pinctrl-sun50i-h6-r.c)
- [H6 DTSI](https://github.com/torvalds/linux/blob/master/arch/arm64/boot/dts/allwinner/sun50i-h6.dtsi)
- [Tanix common DTSI](https://github.com/torvalds/linux/blob/master/arch/arm64/boot/dts/allwinner/sun50i-h6-tanix.dtsi)
- [TX6 DTS](https://github.com/torvalds/linux/blob/master/arch/arm64/boot/dts/allwinner/sun50i-h6-tanix-tx6.dts)
- [TX6 runtime pinctrl research](https://milaw.biz/wiki/doku.php?id=libreelec:tanix_tx6)
- [Linux pinctrl documentation](https://docs.kernel.org/driver-api/pin-control.html)
- [libgpiod](https://git.kernel.org/pub/scm/libs/libgpiod/libgpiod.git/)

### UART

- [LibreELEC TX6 research](https://forum.libreelec.tv/thread/17636-tanix-tx6/)
- [UART footprint discussion](https://forum.libreelec.tv/thread/17636-tanix-tx6/?pageNo=2)

### Auxiliary display

- [Original FD650 patch](https://lists.infradead.org/pipermail/linux-arm-kernel/2021-November/697777.html)
- [TM16xx display driver](https://github.com/jefflessard/tm16xx-display)
- [TX6 display overlay](https://github.com/jefflessard/tm16xx-display/blob/main/devices/tanix-tx6-allwinner-h6.dtso)

### Graphics and video

- [Mesa Panfrost](https://docs.mesa3d.org/drivers/panfrost.html)
- [Linux-sunxi Cedrus](https://linux-sunxi.org/Sunxi-Cedrus)
- [LibreELEC](https://github.com/LibreELEC/LibreELEC.tv)
- [FFmpeg](https://github.com/FFmpeg/FFmpeg)

### AC200

- [Armbian Patchwork](https://patchwork.armbian.eu/)
- [November 2026 AC200 patch series](https://lists.openwall.net/linux-kernel/2026/11/15/1056)
- [AC200 companion chip commit](https://git.kernel.org/sunxi/linux/c/16272a829005)
- [Tanix Ethernet commit](https://git.kernel.org/sunxi/linux/c/836398c4e1f2)

---

## Contributing

Contributions from the Linux-sunxi, embedded Linux, hardware hacking and cybersecurity communities are welcome.

Useful contributions include:

- PCB photographs.
- Board revision identification.
- Component datasheets.
- GPIO maps.
- UART captures.
- PMIC identification.
- DRAM configurations.
- Bootloader patches.
- Device Tree overlays.
- Kernel improvements.
- AC200 driver support.
- FD650 integration.
- GPU and VPU findings.
- Thermal measurements.
- Power measurements.

For firmware security contributions, use `cyber-research`.

Each contribution should document the hardware revision, software configuration and experimental conditions.

Failed experiments are valuable research artifacts.

---

## Responsible Research

Hardware and firmware investigations are conducted on authorized devices within controlled environments.

Sensitive network captures, credentials, private keys, device-specific secrets and unauthorized proprietary firmware images are excluded from the repository.

Working configurations, electrical limits, thermal protections and recovery mechanisms are preserved.

Third-party contributions retain their original attribution and license requirements.

---

## Acknowledgements

Special thanks to the Linux-sunxi, Armbian, LibreELEC, U-Boot, Mesa and embedded Linux communities.

In particular, the work published by Jernej Skrabec, Chen-Yu Tsai, Jean-François Lessard, ukmark62, ktkd, Kirich and other community contributors provides valuable technical foundations for this research.

---

## Project Philosophy

```text
$ cat /proc/project/philosophy

Understand the silicon.
Trace the PCB.
Follow the boot chain.
Read the source.
Question the firmware.
Measure the hardware.
Document the failures.
Reuse the device.
Share the knowledge.
```

Making Linux boot is only the beginning.

Understanding why it boots, why it fails and what the hardware can actually deliver is the real engineering challenge.

**Hardware RE | Embedded Linux | Linux-sunxi | GPIO Hacking | Silicon Research**
