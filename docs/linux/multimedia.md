# GPU, VPU & display acceleration

[Project home](../../README.md) · [Documentation index](../README.md)

## GPU Architecture

### ARM Mali-T720 MP2

The Mali-T720 belongs to the ARM Midgard GPU family. It shares system memory with the CPU, video engines and display subsystem.

| Feature | Specification |
|---|---|
| GPU | Mali-T720 MP2 |
| Architecture | Midgard |
| Shader cores | 2 |
| Memory | Shared DRAM |
| Kernel driver | Panfrost |
| Userspace driver | Mesa |
| OpenGL ES under Mesa | 2.0 |
| Desktop OpenGL | 2.1 |
| OpenCL | Rusticl, build-dependent; to qualify |
| Vulkan | No PanVK support for T720 |

Vendor graphics specifications and open-source driver capabilities must not be confused.

### Graphics software stack

```mermaid
flowchart TD
    APP["Linux Application"]
    API["OpenGL / EGL"]
    MESA["Mesa Gallium"]
    PAN["Panfrost"]
    DRM["Linux DRM"]
    GPU["Mali-T720"]
    RAM["Shared DRAM"]

    APP --> API --> MESA --> PAN --> DRM --> GPU
    GPU <--> RAM
```

### Community research

The open-source Panfrost project provides the foundation for GPU acceleration on the H6. The historical ktkd Linux 5.7 port also documents functional OpenGL ES acceleration on an H6 TV box.

- [Mesa Panfrost documentation](https://docs.mesa3d.org/drivers/panfrost.html)
- [Historical H6 kernel port](https://github.com/ktkd/linux-5.7-h6-mainline)

### Runtime qualification

```bash
ls -l /dev/dri

glxinfo -B

eglinfo
```

GPU qualification includes:

- DRM device initialization.
- Hardware renderer detection.
- EGL support.
- OpenGL ES extensions.
- Shader throughput.
- GPU clock management.
- GPU thermal behavior.
- Memory bandwidth.
- Desktop acceleration.
- Graphics and video workload contention.

A renderer identifying itself as `llvmpipe` indicates software rendering rather than Mali hardware acceleration.

---

## Video Processing Unit

The H6 integrates dedicated video processing hardware that operates independently of the Mali GPU.

The distinction between graphics rendering, video decoding, encoding and display composition is essential.

### Hardware decoding

Conservative capability references from the H6 V200 datasheet; the precise profiles and limits must be validated:

| Codec | Resolution / Frame rate |
|---|---|
| H.265 / HEVC Main10 | 4K / 60 FPS |
| H.264 / AVC | 4K / 30 FPS |
| VP9 Profile 0/2 | 4K / 30 FPS |
| VP8 | 1080p / 60 FPS |
| MPEG-1 | 1080p / 60 FPS |
| MPEG-2 | 1080p / 60 FPS |
| MPEG-4 | 1080p / 60 FPS |
| H.263 | 1080p / 60 FPS |
| VC-1 | 1080p / 60 FPS |
| AVS / AVS+ | 1080p / 60 FPS |
| Xvid | 1080p / 60 FPS |
| AV1 | No dedicated decoder documented |

### Hardware encoding

| Codec | Datasheet capability reference |
|---|---|
| H.264 | 1080p / 60 FPS |
| JPEG | Up to 4080 × 4080 |
| HEVC | Not documented |
| AV1 | Not documented |

Earlier H6 commercial briefs mention higher multimedia limits. The V200 technical datasheet is used as the conservative qualification reference.

### Linux driver architecture

```mermaid
flowchart TD
    APP["FFmpeg / GStreamer / Kodi"]
    API["V4L2 Request API"]
    CED["Cedrus"]
    HAN["Hantro G2"]
    DEC["Hardware decoding"]
    BUF["DMA-BUF"]
    DRM["DRM / KMS"]
    DISP["DE3.0 / HDMI"]

    APP --> API
    API --> CED
    API --> HAN
    CED --> DEC
    HAN --> DEC
    DEC --> BUF --> DRM --> DISP
```

### Research matrix

| Function | Linux candidate | Target status |
|---|---|---|
| H.264 decoding | Cedrus | To qualify |
| HEVC decoding | Cedrus | To qualify |
| HEVC Main10 | Cedrus | To qualify |
| VP9 decoding | Hantro G2 | To qualify |
| Video encoding | Separate research | Open |
| Zero-copy pipeline | DMA-BUF | To qualify |
| Display presentation | DRM/KMS | To qualify |

### Runtime enumeration

```bash
v4l2-ctl --list-devices

media-ctl -p

ffmpeg -hwaccels
```

Codec qualification requires measurements of:

- Resolution and frame rate.
- Dropped frames.
- Decoder initialization.
- CPU utilization.
- Memory utilization.
- Temperature.
- Power consumption.
- Audio/video synchronization.

The presence of `/dev/video*` does not establish functional hardware decoding.

### Community references

- [Linux-sunxi Cedrus](https://linux-sunxi.org/Sunxi-Cedrus)
- [Linux media subsystem](https://docs.kernel.org/userspace-api/media/)
- [LibreELEC](https://github.com/LibreELEC/LibreELEC.tv)
- [FFmpeg](https://github.com/FFmpeg/FFmpeg)
- [GStreamer](https://gstreamer.freedesktop.org/)

LibreELEC is particularly useful as a comparative environment for multimedia support.

---

## Display Engine

The Allwinner Display Engine handles composition, scaling, color conversion and framebuffer presentation. It is independent of the Mali rendering engine.

| Feature | Silicon capability reference |
|---|---|
| Display engine | DE3.0 |
| HDMI | HDMI 2.0a |
| HDMI resolution | 4K / 60 Hz |
| Color depth | 8-bit / 10-bit |
| HDR | Hardware capability |
| HDMI CEC | Integrated |
| HDCP | 1.4 / 2.2 capability |
| RGB LCD | 1080p / 60 Hz |
| Analog video | PAL / NTSC |

### Linux integration

```text
Userspace framebuffer / Video buffers
                |
                v
             DRM/KMS
                |
                v
       Display Engine 3.0
                |
                v
        Timing controller
                |
                v
            HDMI PHY
                |
                v
             Display
```

Research includes:

- Sun4i DRM.
- Hardware composition.
- Display planes.
- EDID.
- HDMI PHY initialization.
- HDMI audio.
- Color formats.
- Buffer sharing.
- Video scaling.
- Additional display interface feasibility.

The RGB LCD capabilities documented at SoC level are not necessarily routed on the TV box.

---
