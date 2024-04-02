import RPi.GPIO as GPIO
import time
import csv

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

    # Initialize variables
    pulse_start = time.time()
    pulse_end = time.time()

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

try:
    with open('distance_measurements.csv', 'w', newline='') as csvfile:
        fieldnames = ['Timestamp', 'Distance (cm)']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()
        
        while True:
            dist = measure_distance()
            timestamp = time.strftime('%Y-%m-%d %H:%M:%S')
            writer.writerow({'Timestamp': timestamp, 'Distance (cm)': dist})
            time.sleep(1)

except KeyboardInterrupt:
    GPIO.cleanup()
