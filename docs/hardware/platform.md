# Target hardware & PCB investigation

[Project home](../../README.md) · [Documentation index](../README.md)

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
