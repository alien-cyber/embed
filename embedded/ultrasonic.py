import RPi.GPIO as GPIO
import time

TRIG = 23
ECHO = 24

GPIO.setmode(GPIO.BCM)
GPIO.setup(TRIG, GPIO.OUT)
GPIO.setup(ECHO, GPIO.IN)

print("Ultrasonic Sensor Test Running...")

def get_distance():
    GPIO.output(TRIG, False)
    time.sleep(0.1)

    GPIO.output(TRIG, True)
    time.sleep(0.00001)
    GPIO.output(TRIG, False)

    while GPIO.input(ECHO) == 0:
        pulse_start = time.time()

    while GPIO.input(ECHO) == 1:
        pulse_end = time.time()

    pulse_duration = pulse_end - pulse_start
    distance = pulse_duration * 17150
    return round(distance, 2)

try:
    while True:
        dist = get_distance()
        print("Distance:", dist, "cm")

        if dist < 20:
            print("Obstacle Detected!")

        time.sleep(1)

except KeyboardInterrupt:
    GPIO.cleanup()


# Connections

# VCC	5V
# GND	GND
# TRIG	GPIO23
# ECHO	GPIO24 (through voltage divider)