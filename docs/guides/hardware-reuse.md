# What to do with the box

The original idea was to find a cheaper alternative to a Raspberry Pi. A small headless Linux server is the first thing worth trying, provided Ethernet and storage are stable.

Other uses depend on what the hardware tests show:

| Use | Check first |
|---|---|
| DNS filtering, Git server or monitoring | Network, RAM, storage |
| Lightweight desktop or media player | DRM, Panfrost, hardware decoding |
| VPN | CPU throughput and crypto acceleration |
| GPIO / IoT gateway | Pinmux, voltage levels and available pads |
| Containers | RAM and kernel features |
| Front-panel status display | FD650 support |

A USB 3.0 SSD might help with storage. The existing display could show temperature or service status if its driver works. Any fan would need a suitable driver circuit and power supply. None of these configurations has been tested on this board yet.
