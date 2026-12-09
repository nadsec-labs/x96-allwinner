# To do

Armbian boots. The H6/TX6 reference, U-Boot configuration, community PCB photos and upstream DTS are already documented.

- [ ] Save the current installation and record kernel, DTB, SPL/U-Boot and boot medium.
- [ ] Identify the PCB revision, SoC, regulators, DRAM and eMMC; recover earlier boot logs and patches.
- [ ] Map UART and unused GPIO, verify signal levels, then test the FD650 display.
- [ ] Check AC200 Ethernet, USB and storage on the running kernel; compare with upstream patches.
- [ ] Test Panfrost rendering, video decoding (H.264, HEVC, VP9), encoding and the crypto engine separately.
- [ ] Record idle and sustained CPU/GPU/VPU temperatures, clocks, throughput, memory stability and power consumption.
- [ ] Test cooling changes and endurance once safe operating limits are known.
- [ ] Try a headless Linux service, lightweight desktop, multimedia player or GPIO monitoring node, depending on results.

Android firmware analysis has its [own checklist](https://github.com/nadsec-labs/x96-allwinner/blob/cyber-research/ROADMAP.md).
