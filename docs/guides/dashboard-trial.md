# Can a used T95 MAX run a dashboard for 30 minutes?

## What is known

Armbian is installed on the unit sold as T95 MAX / NN33951-MAX. The Tanix TX6 board configuration is a reference, not proof of the actual PCB, active Device Tree or working peripherals. The [baseline](../../BASELINE.md) distinguishes advertised specifications from observations. The [hardware notes](../hardware/platform.md) explain the board references; use only a photo tied to this unit to document the sample.

## Test one small workload

Use the current Armbian installation without reflashing. Run one dashboard page with a visible refresh counter, no login and no private data. Record the test date, model label, kernel, boot medium, reported RAM/storage and active DTB if identifiable. Note the display resolution, connection type, page refresh period and power measurement setup if one is available.

| Check | Pass criterion | Result |
| --- | --- | --- |
| HDMI | The dashboard is readable at the chosen resolution without signal loss during the trial | Not tested here |
| Network | The box keeps reaching the dashboard source over the chosen connection during the trial | Not tested here |
| Refresh | The visible counter advances at the configured interval over 30 minutes; record missed updates separately | Not tested here |
| Reboot | After a normal reboot the dashboard returns according to the stated setup; record time and any manual steps | Not tested here |

Record the total cost of the box and any required power supply, storage and adapter. For a Raspberry Pi comparison, use the same workload and account for the same accessories; do not infer relative power or performance without equivalent measurements. Publish the outcome and a redacted photo or screenshot only after testing. Keep full device logs and identifying details local.

A pass would support this one workload on this unit, not establish it as a general PC replacement. A failure is useful too: report whether it came from display, networking, refresh or recovery.
