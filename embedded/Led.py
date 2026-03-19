import RPi.GPIO as GPIO
import time

LED = 18

GPIO.setmode(GPIO.BCM)
GPIO.setup(LED, GPIO.OUT)

try:
    while True:
        GPIO.output(LED, GPIO.HIGH)   # ON
        print("LED ON")
        time.sleep(1)

        GPIO.output(LED, GPIO.LOW)    # OFF
        print("LED OFF")
        time.sleep(1)

except KeyboardInterrupt:
    GPIO.cleanup()


# Connections
# Long leg -> GPIO 18 (Pin 12)
# Short leg -> GND (Pin 6)