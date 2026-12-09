# AC200 Ethernet integration

[Project home](../../README.md) · [Documentation index](../README.md)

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
