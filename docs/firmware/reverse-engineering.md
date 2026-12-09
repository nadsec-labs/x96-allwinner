# Android firmware analysis

The first question is what was shipped on the original Android image. A privileged vendor service is not necessarily malware; the code and its network activity have to be examined together.

## Static analysis

Start with an existing backup or original firmware image. Record its SHA-256, identify the partition layout and extract files locally. In the system and vendor partitions, look at:

- Boot images, init scripts and services.
- APKs, native ELF binaries and loaded libraries.
- Privileged permissions and persistence mechanisms.
- Device Tree and vendor configuration.
- Update mechanisms, certificate stores and embedded credentials (never publish their values).

Binwalk, JADX, APKTool, Ghidra and readelf are useful here. Record the path and hash of each interesting file so it can be found again.

## Runtime checks

On an authorized Android box, compare the static findings with running processes, loaded libraries, service permissions, filesystem activity and update behavior. Collect DNS and outbound connection metadata on the [isolated network](../lab/network-laboratory.md).

Use the [ADB scanner](../detection/adb-ioc-scanner.md) for known indicators. Treat matches as leads, not proof of infection. Keep samples and raw logs local; don't execute recovered payloads or contact live C2 servers.

The working Armbian installation does not need to be replaced for this. A separate Android box or a suitable firmware backup is needed first.

[H6 hardware and boot notes](https://github.com/nadsec-labs/x96-allwinner/tree/main)
