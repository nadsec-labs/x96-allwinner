# Power management, PMIC & DRAM

[Project home](../../README.md) · [Documentation index](../README.md)

## Power Management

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

An AXP PMIC is possible on some Allwinner boards, but I haven't identified one on this PCB.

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

A fixed-regulator node tells Linux what supply to expect; it doesn't identify the chip providing it.

### Linux enumeration

```bash
ls /sys/class/regulator/

cat /sys/kernel/debug/regulator/regulator_summary
```

The second command requires the appropriate kernel debugging interface and permissions.

Identify the regulator and measure the rails before changing anything. Do not apply a voltage taken from another board's DTS.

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
