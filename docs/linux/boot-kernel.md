# Linux-sunxi, boot chain & kernel engineering

[Project home](../../README.md) · [Documentation index](../README.md)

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
