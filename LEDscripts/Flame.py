from sense_hat import SenseHat
from time import sleep
import random

sense = SenseHat()

BLACK   = [0, 0, 0]
RED     = [255, 40, 0]
ORANGE  = [255, 100, 0]
YELLOW  = [255, 200, 0]
WHITE   = [255, 255, 200]  # occasional spark

palette = [BLACK, RED, ORANGE, YELLOW]

def flicker(color, variance=50):
    """Random brightness flicker with smaller, smoother range."""
    flick = random.randint(-variance, variance)
    return [max(0, min(255, c + flick)) for c in color]

def flame_pattern():
    """Generate an 8x8 flame-like pixel pattern with distortion and sparks."""
    base_shape = [
        [0,0,0,0,0,0,0,0],
        [0,0,0,3,3,0,0,0],
        [0,0,3,3,3,3,0,0],
        [0,3,3,3,3,3,3,0],
        [0,3,3,2,2,3,3,0],
        [0,1,2,2,2,2,1,0],
        [0,1,1,2,2,1,1,0],
        [0,0,1,1,1,1,0,0]
    ]

    pixels = []
    for y in range(8):
        for x in range(8):
            val = base_shape[y][x]

            # Random distortion of flame edges
            if val != 0 and random.random() < 0.08:
                val = max(1, val - 1)  # sometimes shift color downwards

            if val == 1:
                pixels.append(flicker(RED, 30))
            elif val == 2:
                pixels.append(flicker(ORANGE, 40))
            elif val == 3:
                pixels.append(flicker(YELLOW, 60))
            else:
                # Occasional faint glow instead of pure black
                if random.random() < 0.05:
                    pixels.append(flicker(RED, 20))
                else:
                    pixels.append(BLACK)

            # Sparks: bright pixel that appears randomly near top
            if y < 3 and random.random() < 0.02:
                pixels[-1] = WHITE

    return pixels

try:
    while True:
        sense.set_pixels(flame_pattern())
        sleep(0.08)  # faster refresh for smoother animation
except KeyboardInterrupt:
    sense.clear()
