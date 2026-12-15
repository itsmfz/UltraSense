<p align="center">
  <img src="docs/assets/banner.svg" alt="UltraSense — Water level monitoring · Raspberry Pi · HC-SR04 · Python" width="100%">
</p>

<p align="center"><strong>Log the distance to a water surface at regular intervals and record sudden changes in between.</strong></p>

<p align="center">
  <a href="#prototype">Prototype</a> &nbsp;·&nbsp; <a href="#logging-behavior">Logging behavior</a> &nbsp;·&nbsp; <a href="#quick-start">Quick start</a> &nbsp;·&nbsp; <a href="algo.py">Source</a> &nbsp;·&nbsp; <a href="UltraSonic.SLDPRT">Enclosure</a>
</p>

---

## Prototype

UltraSense uses a Raspberry Pi and an HC-SR04 ultrasonic sensor to track changes in the distance to a water surface. The original project explored low-cost monitoring of water levels in sewers.

| Enclosure | Interior |
| --- | --- |
| ![Exterior of the prototype enclosure](https://github.com/itsmfz/GyroLevel/assets/95509101/2fa2fe35-b277-4a5e-899e-9fb94b1ea1b8) | ![Interior with the lid removed](https://github.com/itsmfz/GyroLevel/assets/95509101/ac3b669a-f0c3-47a7-8197-0abd4c1d5cb9) |

The [SolidWorks part](UltraSonic.SLDPRT) describes the housing. The original prototype also included a portable battery and a mobile router.

## Logging behavior

[algo.py](algo.py) calculates distance from the duration of the echo pulse. It appends the timestamp, measured distance and event label to `distance_readings.csv`.

| Interval | Rule |
| --- | --- |
| **0.1 s** | Look for a change of at least 20% from the previous reading. The next two checks use a 5% threshold to track continuing changes. |
| **1.0 s** | Save a regular reading even when the distance stays steady. |

The thresholds respond to changes in **either direction**. A change label alone cannot establish that the water level has risen. Compare the distance values against the fixed mounting height.

## Quick start

Review the [capture loop](algo.py) and confirm the hardware configuration on a prepared Raspberry Pi with Python 3 and `RPi.GPIO`. The echo loops currently wait without a timeout. Use a supervised bench setup.

```sh
python3 algo.py
```

Stop with **Ctrl+C** to invoke the cleanup handler. Inspect the CSV in the working directory and compare the regular samples with the event rows.

<details>
<summary>Original prototype photos and recording session</summary>

![Prototype components](https://github.com/itsmfz/GyroLevel/assets/95509101/9e247285-20c4-4100-b45b-9a0dc66d3ca0)

![Original sensor setup](https://github.com/itsmfz/GyroLevel/assets/95509101/f1006d21-0bf7-4ae8-9872-56a09eb19a7d)

![Capture session](https://github.com/itsmfz/GyroLevel/assets/95509101/5b3879a2-c984-48d9-9166-99be620826f2)

</details>
