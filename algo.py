import RPi.GPIO as GPIO
import time
import csv
import os

# Define GPIO pins
TRIG = 2
ECHO = 3

# Setup GPIO
GPIO.setmode(GPIO.BCM)
GPIO.setup(TRIG, GPIO.OUT)
GPIO.setup(ECHO, GPIO.IN)

def measure_distance():
    # Trigger the sensor
    GPIO.output(TRIG, True)
    time.sleep(0.00001)
    GPIO.output(TRIG, False)

    # Wait for echo response
    while GPIO.input(ECHO) == 0:
        pulse_start = time.time()

    while GPIO.input(ECHO) == 1:
        pulse_end = time.time()

    # Calculate pulse duration
    pulse_duration = pulse_end - pulse_start

    # Calculate distance (speed of sound is 343m/s)
    distance = pulse_duration * 17150
    distance = round(distance, 2)

    return distance

def write_to_csv(distance, interval):
    with open('distance_readings.csv', mode='a') as file:
        writer = csv.writer(file)
        timestamp = time.strftime('%Y-%m-%d %H:%M:%S.%f')[:-3]  # Include milliseconds
        writer.writerow([timestamp, distance, interval])

try:
    interval_a = 0.1  # Change the interval_a here
    interval_b = 1.0  # Change the interval_b here
    last_dist = None
    count = None  # Initialize count outside of the loop
    last_time_a = time.time()
    last_time_b = time.time()

    while True:
        current_time = time.time()


        if current_time - last_time_a >= interval_a:
            dist = measure_distance()
            if last_dist is not None and (dist >= 1.2 * last_dist or dist <= 0.8 * last_dist):  # Adjusted parentheses
                write_to_csv(dist, 'Change')
                count = 1
            elif last_dist is not None and ((dist >= 1.05 * last_dist and count == 1) or (dist <= 0.95 * last_dist and count == 1)):  # Corrected the equality comparison
                write_to_csv(dist, 'Change Continued')
                count = 2
            elif last_dist is not None and ((dist >= 1.05 * last_dist and count == 2) or (dist <= 0.95 * last_dist and count == 2)):  # Corrected the equality comparison
                write_to_csv(dist, 'Change Continuous, Water levels are increasing')
                count = 3
            else:
                count = 0
            last_dist = dist
            last_time_a = current_time

        if current_time - last_time_b >= interval_b:
            dist = measure_distance()
            write_to_csv(dist, 'Regular')
            last_time_b = current_time

except KeyboardInterrupt:
    GPIO.cleanup()
