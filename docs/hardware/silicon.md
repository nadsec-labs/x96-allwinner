# Allwinner H6 silicon architecture

[Project home](../../README.md) · [Documentation index](../README.md)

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
