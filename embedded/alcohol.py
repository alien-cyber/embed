#connections
# VCC  5V (Pin 2)
# GND  GND (Pin 6)
# DOUT GPIO 17 (Pin 11)

# Note: Ignore the AOUT pin. Use the onboard potentiometer on the MQ-3 module to set the sensitivity threshold (turn it until the onboard LED triggers at your desired alcohol level).


# pip install RPi.GPIO

import RPi.GPIO as GPIO
import time
from datetime import datetime

# Pin Configuration
DOUT_PIN = 17   # Digital output from MQ-3

# GPIO Setup
GPIO.setmode(GPIO.BCM)
GPIO.setup(DOUT_PIN, GPIO.IN)

print("=" * 45)
print("   MQ-3 Alcohol Sensor - Raspberry Pi 4")
print("=" * 45)
print("Sensor warming up, please wait 20 seconds...")
time.sleep(20)
print("Ready! Monitoring started...\n")


def get_status(digital_value):
    """
    MQ-3 DOUT: 
      LOW  (0) = Alcohol Detected (above threshold)
      HIGH (1) = Clean Air (below threshold)
    """
    if digital_value == 0:
        return "⚠️  ALCOHOL DETECTED!"
    else:
        return "✅  Clean Air"


try:
    previous_state = None

    while True:
        sensor_value = GPIO.input(DOUT_PIN)
        status = get_status(sensor_value)
        timestamp = datetime.now().strftime("%H:%M:%S")

        # Print only when state changes (less cluttered output)
        if sensor_value != previous_state:
            print(f"[{timestamp}] Status changed → {status}")
            previous_state = sensor_value

        # Always show live reading every second
        print(f"[{timestamp}] DOUT: {sensor_value} | {status}", end="\r")

        time.sleep(0.5)

except KeyboardInterrupt:
    print("\n\nMonitoring stopped by user.")

finally:
    GPIO.cleanup()
    print("GPIO cleanup done.")