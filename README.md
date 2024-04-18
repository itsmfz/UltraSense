# GyroLevel

This project was designed with the interntrion of creating an inexpensive device which can be used to detect water levels in sewers. 
![IMG_0523](https://github.com/itsmfz/GyroLevel/assets/95509101/9e247285-20c4-4100-b45b-9a0dc66d3ca0)

The image below shows the connection of the device to the raspberry pi, the connections are done in such a way that the raspberry pi supports the 5V need of the Ultrasonic sensor.
![IMG_0521](https://github.com/itsmfz/GyroLevel/assets/95509101/dae2bb2e-dd8c-4a39-bb41-df35871ed7ce)

The device consists of three parts; Raspberry Pi, 12000MaH Powerbank and HC-SR04. The image below is a cut model of the device and shows where the devices will be places.

The code is written to detect water levels at two preset intervals. The first interval indicates more frequent checks and these checks will allow us to detect the change in water levels and depending on the conditions, if passed then this will be recorded to the csv file. The second interval is to record the water levels, and regardless of the condition the water level will be recorded. As mentioned in the piece of code below.

