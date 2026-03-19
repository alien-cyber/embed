# pip install adafruit-circuitpython-dht
# sudo apt install libgpiod2 -y


#connections

# VCC  3.3V (Pin 1)
# GND   GND (Pin 6)
# DATA  GPIO 4 (Pin 7)


import adafruit_dht
import board
import time

# Use adafruit_dht.DHT11 for DHT11 sensor
sensor = adafruit_dht.DHT22(board.D4)   # GPIO 4

try:
    while True:
        temp = sensor.temperature        # °C
        humi = sensor.humidity           # %

        print(f"Temp: {temp:.1f}°C  |  Humidity: {humi:.1f}%")
        time.sleep(2)

except KeyboardInterrupt:
    sensor.exit()
    print("Stopped.")