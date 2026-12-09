# Hardware qualification baseline

| Item | Status |
|---|---|
| Armbian installation | Established project starting point |
| H6 / TX6 board configuration | Reference; physical PCB identity pending |
| RAM and eMMC capacity | Advertised, not independently measured |
| PMIC and power rails | Reference topology only; component identity pending |
| UART and GPIO | Community and upstream references; physical mapping pending |
| Linux kernel, boot medium, DTB | Active installation inventory pending |
| GPU/VPU, AC200, thermal and DVFS | Driver candidates and test methodology; target results pending |

See the [original qualification protocol](docs/hardware-qualification.md), [target notes](docs/target-h6-tanix-tx6.md) and [roadmap](ROADMAP.md). No benchmark or successful peripheral test is implied by a documented reference. Preserve the working installation and verify electrical limits before any hardware change.
