# Technical references

[Project home](../../README.md) · [Documentation index](../README.md)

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
