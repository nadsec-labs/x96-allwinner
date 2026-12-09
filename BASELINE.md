# Current status

Armbian is installed. There is no new boot log or hardware test result in the repository yet.

| Item | What we know |
|---|---|
| SoC / board | H6 / Tanix TX6 is the working reference; PCB identity still needs checking. |
| RAM / storage | Advertised as 4 GB / 32 GB; not measured. |
| Power | TX6 DTS describes a shared CPU/GPU rail. Actual regulator and voltage unknown. |
| GPIO / UART | Upstream and community pin maps are available; physical pads unverified. |
| Linux | Need kernel version, boot medium, DTB and boot logs. |
| GPU, VPU, Ethernet | Driver references available; no recorded tests on this box. |
| Thermals | No sustained-load measurements yet. |

Start with the [hardware inventory](docs/hardware-qualification.md) and [TX6 source notes](docs/target-h6-tanix-tx6.md).
