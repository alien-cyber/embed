# connection
# VSS  GND 
# VDD  5V 
# V0   Potentiometer middle pin
# RS   GPIO 25
# RW   GND
# EN  GPIO 24

# D4     GPIO 23
# D5    GPIO 17
# D6      GPIO 27
# D7     GPIO 22
# A     5V (220Ω resistor)
# K     GND


# pip install RPLCD


from RPLCD.gpio import CharLCD
import RPi.GPIO as GPIO

lcd = CharLCD(
    numbering_mode=GPIO.BCM,
    cols=16, rows=2,
    pin_rs=25,
    pin_e=24,
    pins_data=[23, 17, 27, 22]   # D4, D5, D6, D7
)

lcd.clear()
lcd.write_string("Hello World!")
lcd.cursor_pos = (1, 0)
lcd.write_string("Raspberry Pi 4")

input("Press Enter to exit...")
lcd.clear()
GPIO.cleanup()