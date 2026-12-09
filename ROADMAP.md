# Research roadmap

[Project home](README.md)

## Roadmap

### Platform baseline

- [x] Allwinner H6 target selected.
- [x] Tanix TX6 reference identified.
- [x] Initial Armbian installation.
- [x] U-Boot board configuration identified.
- [x] Upstream Device Tree references.
- [ ] Active kernel and bootloader baseline.
- [ ] Previous boot experiment consolidation.
- [ ] Historical patch recovery.

### Hardware research

- [x] Community PCB photographs identified.
- [x] Reference DRAM configuration identified.
- [x] Reference CPU/GPU regulator topology identified.
- [x] Community teardown reference identified.
- [ ] Physical PCB revision confirmation.
- [ ] Complete component inventory.
- [ ] Physical PMIC/regulator identification.
- [ ] DRAM chip identification.
- [ ] Power rail mapping.

### GPIO and debug

- [x] Historical FEX reference identified.
- [x] Upstream GPIO assignments identified.
- [x] Community UART footprint identified.
- [x] Runtime community pinmux capture identified.
- [x] FD650 display bus identified.
- [x] TX6-specific display overlay identified.
- [ ] Active GPIO inventory.
- [ ] Physical test-pad mapping.
- [ ] Electrical domain validation.
- [ ] UART capture.
- [ ] Front-display integration.
- [ ] Hardware expansion qualification.

### Kernel and acceleration

- [x] Historical Linux 5.7 research identified.
- [x] AC200 upstream development identified.
- [x] Panfrost capabilities documented.
- [x] VPU driver candidates identified.
- [ ] Current AC200 support qualification.
- [ ] GPU rendering qualification.
- [ ] Hardware decoding qualification.
- [ ] Hardware encoding investigation.
- [ ] Crypto Engine qualification.
- [ ] Maintained kernel build.

### Performance

- [ ] CPU benchmarking.
- [ ] Memory stability.
- [ ] Storage performance.
- [ ] Network throughput.
- [ ] Thermal baseline.
- [ ] DVFS analysis.
- [ ] Sustained CPU workload.
- [ ] GPU benchmark.
- [ ] VPU benchmark.
- [ ] Power consumption.
- [ ] Cooling optimization.
- [ ] Endurance testing.

### Security

The firmware acquisition, fingerprinting, partition inventory, static/dynamic analysis, network behavior, persistence analysis, attack surface assessment and findings roadmap is maintained in [cyber-research](https://github.com/nad-c/x96-allwinner/blob/cyber-research/docs/firmware-security-research.md).

### Hardware reuse

- [ ] Headless server.
- [ ] Lightweight desktop.
- [ ] Network monitoring node.
- [ ] Embedded GPIO experiments.
- [ ] Front-panel monitoring.
- [ ] IoT gateway.
- [ ] Multimedia acceleration.
- [ ] Reproducible deployment.

---
