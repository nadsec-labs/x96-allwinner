# X96 Allwinner

I started this project to see whether a cheap Android TV box could replace a Raspberry Pi for small Linux workloads. Armbian is already installed; the next step is to find out which parts of the hardware actually work.

The board is sold as a T95 MAX (NN33951-MAX), with 4 GB RAM and 32 GB storage. I'm using the Allwinner H6 Tanix TX6 board configuration as a starting point. That does not mean the two PCBs are identical.

## First use-case check: a daily dashboard

Can this T95 MAX keep a dashboard readable and refreshing for 30 minutes, then recover after a normal reboot? The [test sheet](docs/guides/dashboard-trial.md) defines the display, network, refresh and reboot checks. It does not require reflashing. Results are not yet published.


## Start with the evidence

| Available in this repository | Not established for this unit |
| --- | --- |
| [Baseline and evidence gaps](BASELINE.md) | Exact PCB revision, measured RAM/storage and active DTB |
| [Read-only Linux inventory](scripts/collect-linux.sh) and [thermal sampler](scripts/sample-thermal.sh) | Peripheral results, sustained-load behavior and suitability for daily use |
| [Boot and kernel notes](docs/linux/boot-kernel.md) | A validated device-specific Device Tree or U-Boot patch |

## Hardware notes

- [Board and PCB photos](docs/hardware/platform.md)
- [H6 CPU, buses and peripherals](docs/hardware/silicon.md)
- [Power rails, PMIC and DRAM](docs/hardware/power-memory.md)
- [GPIO, pinmux and UART](docs/hardware/gpio-debug.md)
- [FD650 display and expansion](docs/hardware/expansion.md)

## Linux

- [BootROM, U-Boot, kernel and Device Tree](docs/linux/boot-kernel.md)
- [Mali-T720, video decoding and display](docs/linux/multimedia.md)
- [AC200 Ethernet](docs/linux/ethernet-ac200.md)
- [Temperature and CPU frequency](docs/performance/thermal-dvfs.md)

The TX6 sources are useful, but they are not test results for this box. The active DTB, exact PCB revision, memory chips and regulators still need checking. See [current status](BASELINE.md) and [next steps](ROADMAP.md).

## Collect information from a running Armbian system

From the repository root on the box:

```sh
sh scripts/collect-linux.sh
mkdir -p evidence
sh scripts/sample-thermal.sh 300 > evidence/thermal-idle.csv
```

See [system inventory](docs/guides/getting-started.md) for additional commands. These scripts collect information; they do not flash the device or start a stress test.

## Android firmware

The [cyber-research branch](https://github.com/nadsec-labs/x96-allwinner/tree/cyber-research) contains an ADB scanner for published Android malware indicators and notes on firmware analysis. I have not established whether the original firmware on this box was infected.

## References

The [documentation index](docs/README.md) includes the qualification notes and [community work](docs/research/community.md). The [source list](docs/research/references.md) links to the datasheets, upstream code and forum discussions. Board photos come from their credited sources.

If you have the same PCB revision, boot logs or a working DTB, see [Contributing](CONTRIBUTING.md).
