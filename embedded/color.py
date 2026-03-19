# connections

# VCC  5V (Pin 2)
# GND  GND (Pin 6)
# S0   GPIO 4 (Pin 7)
# S1   GPIO 17 (Pin 11)
# S2   GPIO 27 (Pin 13)
# S3   GPIO 22 (Pin 15)
# OUT  GPIO 24 (Pin 18)
# OE    GND (Pin 6)

# pip install RPi.GPIO


import RPi.GPIO as GPIO
import time

# Pins
S0, S1, S2, S3, OUT = 4, 17, 27, 22, 24

# Setup
GPIO.setmode(GPIO.BCM)
GPIO.setup([S0, S1, S2, S3], GPIO.OUT)
GPIO.setup(OUT, GPIO.IN, pull_up_down=GPIO.PUD_UP)

# 20% frequency scaling
GPIO.output(S0, GPIO.HIGH)
GPIO.output(S1, GPIO.LOW)

def get_freq(s2, s3):
    GPIO.output(S2, s2)
    GPIO.output(S3, s3)
    time.sleep(0.05)
    start = time.time()
    for _ in range(10):
        GPIO.wait_for_edge(OUT, GPIO.FALLING)
    return 10 / (time.time() - start)

try:
    while True:
        r = get_freq(GPIO.LOW,  GPIO.LOW)
        g = get_freq(GPIO.HIGH, GPIO.HIGH)
        b = get_freq(GPIO.LOW,  GPIO.HIGH)
        print(f"R: {r:.1f}  G: {g:.1f}  B: {b:.1f}")
        time.sleep(0.5)

except KeyboardInterrupt:
    GPIO.cleanup()




#     import RPi.GPIO as GPIO
# import time
# from datetime import datetime

# # Pin definitions
# S0  = 4
# S1  = 17
# S2  = 27
# S3  = 22
# OUT = 24

# # GPIO Setup
# GPIO.setmode(GPIO.BCM)
# GPIO.setup(S0,  GPIO.OUT)
# GPIO.setup(S1,  GPIO.OUT)
# GPIO.setup(S2,  GPIO.OUT)
# GPIO.setup(S3,  GPIO.OUT)
# GPIO.setup(OUT, GPIO.IN, pull_up_down=GPIO.PUD_UP)

# # Frequency scaling 20%
# GPIO.output(S0, GPIO.HIGH)
# GPIO.output(S1, GPIO.LOW)

# # -----------------------------------------------
# # CALIBRATION VALUES — update after calibration!
# # -----------------------------------------------
# WHITE_FREQ = {"r": 280, "g": 340, "b": 300}   # Frequencies on white surface
# BLACK_FREQ = {"r": 40,  "g": 50,  "b": 45}    # Frequencies on black surface


# def get_frequency(s2_val, s3_val, samples=10):
#     GPIO.output(S2, s2_val)
#     GPIO.output(S3, s3_val)
#     time.sleep(0.05)

#     count = 0
#     start = time.time()
#     for _ in range(samples):
#         GPIO.wait_for_edge(OUT, GPIO.FALLING)
#         count += 1

#     duration = time.time() - start
#     return count / duration


# def read_raw():
#     """Read raw R, G, B frequencies."""
#     r = get_frequency(GPIO.LOW,  GPIO.LOW)
#     g = get_frequency(GPIO.HIGH, GPIO.HIGH)
#     b = get_frequency(GPIO.LOW,  GPIO.HIGH)
#     return r, g, b


# def map_to_rgb(r_freq, g_freq, b_freq):
#     """Map raw frequencies to 0-255 RGB values using calibration."""
#     def scale(val, black, white):
#         mapped = (val - black) / (white - black) * 255
#         return max(0, min(255, int(mapped)))

#     r = scale(r_freq, BLACK_FREQ["r"], WHITE_FREQ["r"])
#     g = scale(g_freq, BLACK_FREQ["g"], WHITE_FREQ["g"])
#     b = scale(b_freq, BLACK_FREQ["b"], WHITE_FREQ["b"])
#     return r, g, b


# def detect_color(r, g, b):
#     """Detect basic color name from RGB values."""
#     if r > 200 and g > 200 and b > 200:
#         return "⬜ White"
#     elif r < 50 and g < 50 and b < 50:
#         return "⬛ Black"
#     elif r > g and r > b:
#         if g > 100:
#             return "🟡 Yellow"
#         return "🔴 Red"
#     elif g > r and g > b:
#         return "🟢 Green"
#     elif b > r and b > g:
#         return "🔵 Blue"
#     elif r > 150 and b > 150 and g < 100:
#         return "🟣 Purple"
#     elif r > 200 and g > 100 and b < 80:
#         return "🟠 Orange"
#     else:
#         return "❓ Unknown"


# def calibrate():
#     """Simple calibration routine."""
#     print("\n--- CALIBRATION ---")
#     input("Place sensor on WHITE surface and press Enter...")
#     wr, wg, wb = read_raw()
#     WHITE_FREQ["r"], WHITE_FREQ["g"], WHITE_FREQ["b"] = wr, wg, wb
#     print(f"White: R={wr:.1f} G={wg:.1f} B={wb:.1f}")

#     input("Place sensor on BLACK surface and press Enter...")
#     br, bg, bb = read_raw()
#     BLACK_FREQ["r"], BLACK_FREQ["g"], BLACK_FREQ["b"] = br, bg, bb
#     print(f"Black: R={br:.1f} G={bg:.1f} B={bb:.1f}")

#     print("Calibration done!\n")


# # Run calibration first
# calibrate()

# print("=" * 55)
# print("   TCS3200 - Live Color Detection")
# print("=" * 55)

# try:
#     while True:
#         r_raw, g_raw, b_raw = read_raw()
#         r, g, b = map_to_rgb(r_raw, g_raw, b_raw)
#         color   = detect_color(r, g, b)
#         now     = datetime.now().strftime("%H:%M:%S")

#         print(f"[{now}] RGB({r:3d}, {g:3d}, {b:3d}) | {color}")
#         time.sleep(0.5)

# except KeyboardInterrupt:
#     print("\nStopped.")

# finally:
#     GPIO.cleanup()
#     print("GPIO cleanup done.")
# ```

# ---

# ## Sample Output
# ```
# --- CALIBRATION ---
# Place sensor on WHITE surface and press Enter...
# White: R=285.3 G=342.1 B=305.7
# Place sensor on BLACK surface and press Enter...
# Black: R=41.2  G=52.4  B=46.8
# Calibration done!

# =======================================================
#    TCS3200 - Live Color Detection
# =======================================================
# [10:45:01] RGB(255,  12,  18) | 🔴 Red
# [10:45:02] RGB( 10, 240,  15) | 🟢 Green
# [10:45:03] RGB( 14,  18, 250) | 🔵 Blue
# [10:45:04] RGB(252, 248, 245) | ⬜ White
# [10:45:05] RGB( 8,   6,   9) | ⬛ Black