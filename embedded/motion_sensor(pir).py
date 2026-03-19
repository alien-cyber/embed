import RPi.GPIO as GPIO
import time

PIR_PIN = 17

GPIO.setmode(GPIO.BCM)
GPIO.setup(PIR_PIN, GPIO.IN)

print("PIR Motion Sensor Test Running...")
print("Calibrating... Please wait 30 seconds")

time.sleep(30)

print("Ready!")

try:
    while True:
        if GPIO.input(PIR_PIN):
            print("Motion Detected!")
        else:
            print("No Motion")

        time.sleep(1)

except KeyboardInterrupt:
    GPIO.cleanup()


# Connections

# VCC	5V
# GND	GND
# OUT	GPIO17