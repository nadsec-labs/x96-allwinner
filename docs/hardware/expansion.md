# Front-panel display & hardware expansion

[Project home](../../README.md) · [Documentation index](../README.md)

## FD650 Front Panel Display

[![TX6 front-panel display](https://www.kirich.blog/uploads/posts/2019-01/1548067039_19img_0660-kopiya.jpg)](https://www.kirich.blog/en/reviews/tv-boxes/695-tanix-tx6-tv-box-another-option-based-on-the-allwinner-h6.html)

*Figure 4 — Original TX6 seven-segment display. Source: Kirich technical teardown.*

One of the most useful hardware reuse opportunities is the original front-panel LED display.

### Community reverse engineering

In November 2021, Jernej Skrabec documented the FD650 display controller and its GPIO-driven communication bus.

The original patch exposes the display bus using Linux's `i2c-gpio` driver.

[Original FD650 Device Tree patch](https://lists.infradead.org/pipermail/linux-arm-kernel/2021-November/697777.html)

### Reference interface

| Signal | GPIO |
|---|---|
| SCL | PH5 |
| SDA | PH6 |
| Display controller | FD650 |
| Reference address | 0x24 |
| Bus implementation | i2c-gpio |
| GPIO mode | Open drain |
| Reference timing | 5 µs delay |

### Display communication architecture

```mermaid
flowchart LR
    H6["Allwinner H6"]
    GPIO["GPIO controller"]
    SCL["PH5 / SCL"]
    SDA["PH6 / SDA"]
    FD["FD650"]
    LED["4-digit LED display"]

    H6 --> GPIO
    GPIO --- SCL --- FD
    GPIO --- SDA --- FD
    FD --> LED
```

### TM16xx display driver

Jean-François Lessard subsequently developed a Linux driver for TM16xx-compatible auxiliary displays, including FD650-based implementations.

The project contains a dedicated H6/TX6 Device Tree overlay with:

- GPIO-driven I2C configuration.
- FD650-compatible device definition.
- Four-digit mapping.
- Seven-segment mapping.
- Colon LED definition.

Resources:

- [tm16xx-display](https://github.com/jefflessard/tm16xx-display)
- [TX6-specific overlay](https://github.com/jefflessard/tm16xx-display/blob/main/devices/tanix-tx6-allwinner-h6.dtso)
- [Linux auxdisplay patch series](https://patchew.org/linux/20250628161850.38865-1-jefflessard3%40gmail.com/20250628161850.38865-8-jefflessard3%40gmail.com/)

### Reference display mapping

The community overlay associates the four logical digits with hardware grid indices in reverse order.

| Logical digit | Hardware grid |
|---|---:|
| Digit 0 | 4 |
| Digit 1 | 3 |
| Digit 2 | 2 |
| Digit 3 | 1 |

The reference colon LED is associated with grid 1, segment 7.

### Seven-segment representation

```text
        A
      -----
     |     |
   F |     | B
     |  G  |
      -----
     |     |
   E |     | C
     |     |
      -----
        D
```

The actual controller mapping is handled by the board-specific overlay.

### Repurposing the display

The display could become a compact system health interface.

```text
+-------------------------------+
| CPU / Memory / Thermal state  |
|                               |
|            48.5               |
|                               |
|       Front LED Display       |
+-------------------------------+
```

Illustrative output, not a measured temperature.

Potential display modes:

| Display | Meaning |
|---|---|
| `48.5` | CPU temperature |
| `LOAD` | CPU load mode |
| `UP` | System running |
| `NET` | Network status |
| `FAIL` | Service failure |
| `HOT` | Thermal warning |
| `BOOT` | Boot progress |

### Proposed integration

```mermaid
flowchart TD
    SYS["Linux system metrics"]
    TH["Thermal sysfs"]
    CPU["CPU statistics"]
    MEM["Memory statistics"]
    SVC["Service health"]
    AGENT["Display monitoring daemon"]
    DRV["TM16xx / FD650"]
    LED["Front panel"]

    TH --> SYS
    CPU --> SYS
    MEM --> SYS
    SVC --> SYS
    SYS --> AGENT --> DRV --> LED
```

The original display becomes a useful embedded monitoring interface without adding another external screen.

The existing overlay must be compared with the active Device Tree to avoid duplicate GPIO consumers.

---

## Hardware Expansion

The GPIO research opens several possibilities for extending the platform beyond its original multimedia function.

| Interface | Potential extension |
|---|---|
| GPIO | LEDs and buttons |
| PWM | Fan control |
| I2C | Sensors and OLED displays |
| SPI | TFT display modules |
| UART | Microcontrollers |
| ADC | Analog monitoring |
| USB 3.0 | External SSD |
| USB | Additional network adapter |
| I2S | External audio |
| IR | Remote-control interface |

Candidate peripheral modules:

- SSD1306 OLED.
- ST7789 SPI TFT.
- INA219 power monitor.
- Temperature and humidity sensors.
- GPIO expanders.
- ESP32 communication interfaces.
- External watchdog.
- Cooling fan controller.

These extensions depend on accessible physical signals, compatible voltage levels and available pinmux functions.

A GPIO-controlled fan also requires an appropriate driver circuit and independent power considerations.

---
