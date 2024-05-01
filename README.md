# UltraSense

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

Connections between the HC-SR04 and the Raspberry Pi.
The image below shows the connection of the device to the raspberry pi, the connections are done in such a way that the raspberry pi supports the 5V need of the Ultrasonic sensor.

![IMG_0524](https://github.com/itsmfz/GyroLevel/assets/95509101/f1006d21-0bf7-4ae8-9872-56a09eb19a7d)


The connections are done in a very orderly manner; the "VCC" is connected to the 5V pin as the Gyroscope operated on 5V, the "Trig" and "Echo" are connected to GPIO pins 2 and 3 respectively where the Trig sends a signal and Echo receives the signal back after which the distance is calculated, and finally "Ground" which is connected to the ground pin.

The device consists of three parts; Raspberry Pi, 12000mAh Powerbank, and HC-SR04. The image below is a cut model of the device and shows where the devices will be placed.

## Structure Explanation

When the structure has the necessary components and is ready to be used this is what it looks like from the outside:
![US](https://github.com/itsmfz/GyroLevel/assets/95509101/2fa2fe35-b277-4a5e-899e-9fb94b1ea1b8)


The structure without the lid would look like this:
![IMG_0526](https://github.com/itsmfz/GyroLevel/assets/95509101/ac3b669a-f0c3-47a7-8197-0abd4c1d5cb9)

#### Products used:
- Powerbank - ROMOSS Portable Charger Power Bank 30000mAh Battery Pack
  https://www.amazon.com/ROMOSS-Portable-Charger-Outputs-Compatible/dp/B07H5T9J4L/ref=sr_1_2?crid=1MZYKBFSJ9PO0&dib=eyJ2IjoiMSJ9.YnDxQVo20z8k71o4L7boeofRh0uZkLKtZ8DZiIl_0KLGjHj071QN20LucGBJIEps.Hx9A0YC6luFDD6xmcv07uSC2Y8I3N-il_JM6iTLqLi4&dib_tag=se&keywords=romoss+sense+6+20&qid=1714499410&sprefix=romoss+sense+6+20%2Caps%2C213&sr=8-2
- Micro-computer - Raspberry Pi 4 Computer Model B 8GB
  https://www.amazon.com/Raspberry-Pi-Computer-Suitable-Workstation/dp/B0899VXM8F/ref=sr_1_4?crid=2RTUX8CZ7YWCY&dib=eyJ2IjoiMSJ9.mP4drOfyakW9P2E6ytjWi1Dw0PQxL-Sc1CRzWf-ayOeDjq5kaVXsgYMbr2b_VyGZ5i_Y9hNLb5nJ4o1ViKuSqqiETVOgSFpPNOqD1fFYisiKDTjcAkrNOnYhKW2hjFjeaBAgX4hXyxlkxDB3EaY4uK3a1ilUbZd35BnxGG16dEIzuMzcH3u8judsoWI6STQfSZjF7qk7WDzMXAlkVDp5kP-gzWdfRrYLkwWR4v0B-ds.DPA_qcLlla2ehmKhEimNZ3zDqhYRRpQwDrMGsTJwy4I&dib_tag=se&keywords=Raspberry+pi+4&qid=1714499707&sprefix=raspberry+pi+4%2Caps%2C140&sr=8-4
- Mobile Hotspot - NETGEAR Nighthawk M1 4G LTE WiFi Mobile Hotspot
  https://www.amazon.com/Netgear-Nighthawk-MR1100-GSM-Unlocked/dp/B07G5KWZ3H/ref=sr_1_3?crid=3E8JTMJ3EKFTD&dib=eyJ2IjoiMSJ9.4506b8gNT6FgVb696GXqHhC2G8Ipa6gdFTV6NfVzK1xLZxjrrsPj28aTiDQmYFWxVxYsTx5amDegQGeymvDyu7pdhBLLbruUkQQuQCfXxoHxKGLNCu5yp63fM-k2oIp_wpNFuJm17S342IjBXGAsLAG2XVYWwTjnFlf--g-EDY84gstcZEDyuSc5YqRh8OKuQ-U4PhX7h8YahgdfH0zNBllQ_B2f3bTbyPlLDL4lXwM.ieUGc07DCkUiurtPUiLLmn6JfB6zi0Vw_4iDfDIQ6sE&dib_tag=se&keywords=netgear+mobile+hotspot&qid=1714499765&sprefix=netgear+mobi%2Caps%2C160&sr=8-3
- Breadboard Jumpers - Antrader Breadboard Jumper Wires 40 Pin 10CM Female to Female for Raspberry Pi
  https://www.amazon.com/Antrader-Breadboard-Dupont-Arduino-Raspberry/dp/B07S2RH6Q4/ref=sr_1_1?crid=1K6TAIUXNOT8U&dib=eyJ2IjoiMSJ9.Y9FhYxkQedY0Tkw38wuJZNgP2mPZEHbrXi76SXdsDnI-0ccXj5RKt0GHsYWh6pt-xnBcVc5Q0w0xpjYVQQ8NFivkg8Nco9IRaV8R_ig6iGsMFFU8rZom4L7_zg5h3bzu0dqKxVhehpA168WbP_ReUmq76OmiIW0yueuf5syhpeiLhQV0wUI6zI3BuelCJTz5-N5YG9Mn3HBUzyrMZFHV5jdtvL2uwN387xKl_Hu_O3E.JIPhSjLLpj4PLyAf3kzT8RDYZnpGL0QXZsrLxjZZ3wI&dib_tag=se&keywords=raspberry%2Bpin%2Bconnectors&qid=1714499816&sprefix=raspberry%2Bpin%2Bconnector%2Caps%2C142&sr=8-1&th=1


## Setting up Raspberry Pi: 
Follow the video mentioned below to go ahead and setup your Raspberry pi - https://youtu.be/sq5S1MM2Pmo?si=7Ro-i4f8593x3LmK

Navigate to Geany Programmer's Editor and insert the code mentioned above and save the file as a ".py" file and hit on run, it should look like this: 
![20240430_20h25m28s_grim](https://github.com/itsmfz/GyroLevel/assets/95509101/5b3879a2-c984-48d9-9166-99be620826f2)

The output should appear as a separate text file in the same folder as the code.

## Functionality

The code is written to detect water levels at two preset intervals. The first interval indicates more frequent checks and these checks will allow us to detect the change in water levels and depending on the conditions, if passed then this will be recorded to the CSV file. The second interval is to record the water levels, and regardless of the condition, the water level will be recorded. As mentioned in the piece of code below.



