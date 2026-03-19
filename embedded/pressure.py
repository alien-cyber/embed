# pip install adafruit-circuitpython-bmp280
# pip install adafruit-blinka



# sudo raspi-config
# # Interface Options → I2C → Enable

# # Verify
# i2cdetect -y 1


import board
import busio
import adafruit_bmp280
import time

# I2C setup
i2c = busio.I2C(board.SCL, board.SDA)
sensor = adafruit_bmp280.Adafruit_BMP280_I2C(i2c, address=0x76)

# Set sea level pressure for accurate altitude
sensor.sea_level_pressure = 1013.25

print("=" * 40)
print("  BMP280 - Adafruit Library")
print("=" * 40)

try:
    while True:
        print(f"Temperature : {sensor.temperature:.2f} °C")
        print(f"Pressure    : {sensor.pressure:.2f} hPa")
        print(f"Altitude    : {sensor.altitude:.2f} m")
        print("-" * 30)
        time.sleep(1)

except KeyboardInterrupt:
    print("\nStopped.")

# Connections
# VCC  3.3V (Pin 1)
# GND  GND (Pin 6)
# SDA   GPIO 2 / SDA (Pin 3)
# SCL    GPIO 3 / SCL (Pin 5)
# CSB    3.3V (Pin 1)
# SDO     GND → Address 0x76