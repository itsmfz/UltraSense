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

# Open the file in write mode initially
with open('distance_readings.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['Timestamp', 'Distance', 'Reason'])  # Write the header row

# User-specified variables
a = 0.1  # Interval for using the sensor (in seconds)
b = 1  # Interval for recording to CSV file (in seconds)

# Function to measure distance
def measure_distance():
    GPIO.output(TRIG, True)
    time.sleep(0.00001)
    GPIO.output(TRIG, False)

    while GPIO.input(ECHO) == 0:
        pulse_start = time.time()

    while GPIO.input(ECHO) == 1:
        pulse_end = time.time()

    pulse_duration = pulse_end - pulse_start
    distance = pulse_duration * 17150
    distance = round(distance, 2)

    return distance

# Function to record readings to CSV file
def record_to_csv(timestamp, distance, reason):
    with open('distance_readings.csv', 'a', newline='') as file:  # Append mode ('a') to add records
        writer = csv.writer(file)
        writer.writerow([timestamp, distance, reason])  # Write the data

# Main function
def main():
    last_distance = None
    sensor_timer = 0
    csv_timer = 0
    fluctuation_detected = False
    last_fluctuation_value = None

    while True:
        timestamp = time.strftime('%Y-%m-%d %H:%M:%S.%f')[:-3]  # Milliseconds precision
        
        # Using the sensor
        if sensor_timer >= a:
            dist = measure_distance()
            sensor_timer = 0  # Reset the timer
            
            # Record fluctuation if percentage change is more than 20%
            if last_distance is not None:
                percentage_change = abs((dist - last_distance) / last_distance) * 100
                if percentage_change >= 20:
                    record_to_csv(timestamp, dist, "Fluctuation")
                    fluctuation_detected = True
                    last_fluctuation_value = dist
                elif fluctuation_detected and percentage_change >= 5:
                    record_to_csv(timestamp, dist, "Change Noticed")
                    last_distance = dist  # Update last distance
                    fluctuation_detected = False
                    last_fluctuation_value = None
                elif last_fluctuation_value is not None and dist == last_fluctuation_value:
                    # Skip recording if the next normal reading has the same value as the last fluctuation
                    pass
            else:
                pass  # Skip recording if it's not a fluctuation or change noticed
            
            last_distance = dist  # Update last distance
                
        # Increment sensor timer
        sensor_timer += a

        # Recording to CSV file at interval b only
        if csv_timer >= b:
            if fluctuation_detected:
                record_to_csv(timestamp, last_distance, "Interval B")
            csv_timer = 0  # Reset the timer

        # Increment CSV timer
        csv_timer += a
        
        time.sleep(a)  # Wait for a seconds

try:
    main()
except KeyboardInterrupt:
    GPIO.cleanup()
