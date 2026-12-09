# Community contributions & attribution

[Project home](../../README.md) · [Documentation index](../README.md)

## Community Contributions

Useful prior work on H6 boxes, in chronological order.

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

Check patch compatibility against the kernel tag before applying old fixes.

External code remains subject to its original license and contributor attribution.

---

## Acknowledgements

Thanks to the Linux-sunxi, Armbian, LibreELEC, U-Boot and Mesa communities.

In particular, thanks to Jernej Skrabec, Chen-Yu Tsai, Jean-François Lessard, ukmark62, ktkd and Kirich for the work linked here.
