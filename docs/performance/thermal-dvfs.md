# Thermal engineering & sustained performance

[Project home](../../README.md) · [Documentation index](../README.md)

## Thermal Engineering

[![TX6 cooling assembly](https://www.kirich.blog/uploads/posts/2019-01/1548067029_16img_0652-kopiya.jpg)](https://www.kirich.blog/en/reviews/tv-boxes/695-tanix-tx6-tv-box-another-option-based-on-the-allwinner-h6.html)

*Figure 5 — Original cooling implementation. Source: Kirich.*

The original TX6 teardown documents a relatively compact heatsink and a thermal transfer arrangement involving the enclosure.

Such cooling systems may be adequate for intermittent multimedia usage but require qualification for sustained general-purpose computation.

### DVFS architecture

```mermaid
flowchart TD
    LOAD["CPU / GPU workload"]
    GOV["Frequency governor"]
    OPP["Operating performance points"]
    CLK["Clock configuration"]
    REG["Regulator constraints"]
    THS["Thermal sensor"]
    THERM["Linux thermal framework"]
    COOL["Cooling device"]
    FREQ["Effective frequency"]
    PERF["Sustained throughput"]

    LOAD --> GOV --> OPP
    OPP --> CLK
    OPP --> REG
    CLK --> FREQ
    REG --> FREQ
    LOAD --> THS --> THERM --> COOL --> FREQ
    FREQ --> PERF
```

Frequency reductions can result from several mechanisms:

- Thermal throttling.
- Governor behavior.
- OPP restrictions.
- Electrical constraints.
- Workload changes.
- Kernel policy.
- Power supply instability.

They must be correlated with runtime evidence.

### Qualification protocol

```text
Idle baseline
      |
      v
Progressive workload
      |
      v
Temperature sampling
      |
      v
Frequency sampling
      |
      v
Throughput measurement
      |
      v
Cooling state correlation
      |
      v
Cooldown
```

### Passive thermal sampling

```bash
mkdir -p evidence

sh scripts/sample-thermal.sh 300 \
    > evidence/thermal-idle.csv
```

### Benchmark matrix

| Test | CPU | GPU | VPU | Thermal |
|---|---|---|---|---|
| Idle | Monitor | Monitor | Monitor | Baseline |
| CPU load | Active | Idle | Idle | Measure |
| GPU load | Monitor | Active | Idle | Measure |
| Video playback | Monitor | Monitor | Active | Measure |
| Combined load | Active | Active | Active | Measure |
| Recovery | Idle | Idle | Idle | Measure |

Combined workloads are performed only after individual subsystems and safe operating limits have been established.

### Cooling research

- Heatsink dimensions.
- Thermal interface material.
- Enclosure airflow.
- Passive cooling.
- Active cooling.
- External PWM fan control.
- Power consumption.
- Frequency stability.

The objective is sustained performance within safe electrical and thermal conditions.

Thermal protections remain enabled.

---
