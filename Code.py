# Desert Palette Animation
# Author: Genesis
# Date: 2025-09-17
#
# Concept:
#   A simple 30-second animation on the Feather RP2040’s built-in RGB LED
#   using warm desert-inspired colors: sand, sun, sunset, night.
#
# Notes:
#   - Tested on Adafruit Feather RP2040 (CircuitPython 9.2.9)
# Reference:
#   https://learn.adafruit.com/adafruit-rp2040-prop-maker-feather/neopixel

import time
import board
import neopixel

# Setup on-board NeoPixel
pixel = neopixel.NeoPixel(board.NEOPIXEL, 1, brightness=0.6, auto_write=True)

# Desert color palette (R,G,B)
colors = [
    (194, 178, 128),  # sand
    (255, 140, 0),    # sun
    (178, 34, 34),    # sunset / desert rock
    (10, 20, 60)      # night sky
]

# Run for ~30s (4 colors × 7s = 28s + final off)
for c in colors:
    pixel.fill(c)
    time.sleep(7)

# Turn off LED
pixel.fill((0, 0, 0))
