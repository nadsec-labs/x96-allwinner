# GPIO, pinmux & UART

[Project home](../../README.md) · [Documentation index](../README.md)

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
