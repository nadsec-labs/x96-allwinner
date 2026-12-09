# Repurposing the TV box

[Project home](../../README.md) · [Documentation index](../README.md)

## Hardware Repurposing

The long-term objective is to transform the TV box into a useful Linux computing node.

| Workload | Main hardware dependency |
|---|---|
| Linux microserver | CPU / RAM / storage |
| Lightweight desktop | GPU / display |
| DNS filtering | Network |
| Git server | Storage |
| Network monitoring | Ethernet / USB |
| VPN gateway | CPU / Crypto Engine |
| Security lab node | Linux / networking |
| IoT gateway | GPIO / UART / I2C |
| Edge computing | CPU / memory |
| Hardware monitoring | GPIO / FD650 |
| Lightweight containers | RAM / kernel |
| Multimedia player | VPU / DE3 |
| Video processing | Hardware codecs |
| Low-cost SBC alternative | Overall stability |

### Example headless configuration

```mermaid
flowchart LR
    TV["Allwinner H6 Linux node"]
    SSD["USB 3.0 SSD"]
    LAN["Isolated network"]
    DISP["FD650 status display"]
    FAN["Cooling controller"]
    SVC["Linux services"]

    SSD --- TV
    LAN --- TV
    TV --> DISP
    TV --> FAN
    TV --> SVC
```

The example represents a proposed configuration.

Its feasibility depends on hardware qualification, especially power delivery, cooling and GPIO accessibility.

---
