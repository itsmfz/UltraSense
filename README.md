# GyroLevel

## Introduction

This project was designed with the intention of creating an inexpensive device which can be used to detect water levels in sewers.

![IMG_0523](https://github.com/itsmfz/GyroLevel/assets/95509101/9e247285-20c4-4100-b45b-9a0dc66d3ca0)

## Device Setup
Project very precise only need a few things:

- Raspberry Pi.
- HC-SR04.
- GPiO pin connectors.

These items are key to understand the vision of the project and the main goal, while we took it up a notch by designing and attaining a few more components to meet our needs and that will invovlve:

- A 12,000 MaH Powerbank.
- NetGear Nighthawk M1 Router.
- 3D printed model of the case that will carry hold the devices.

### Connections between the HC-SR04 and the Raspberry Pi.
The image below shows the connection of the device to the raspberry pi, the connections are done in such a way that the raspberry pi supports the 5V need of the Ultrasonic sensor.
![IMG_0521](https://github.com/itsmfz/GyroLevel/assets/95509101/dae2bb2e-dd8c-4a39-bb41-df35871ed7ce)

The connections are done in a very orderly manner; the "VCC" is connected to the 5V pin as the Gyroscope operated on 5V, the "Trig" and "Echo" are connected to GPIO pins 2 and 3 respectively where the Trig sends a signal and Echo receives the signal back after which the distance is calculated, and finally "Ground" which is connected to the ground pin.

The device consists of three parts; Raspberry Pi, 12000mAh Powerbank, and HC-SR04. The image below is a cut model of the device and shows where the devices will be placed.

## Functionality

The code is written to detect water levels at two preset intervals. The first interval indicates more frequent checks and these checks will allow us to detect the change in water levels and depending on the conditions, if passed then this will be recorded to the CSV file. The second interval is to record the water levels, and regardless of the condition, the water level will be recorded. As mentioned in the piece of code below.

## License

