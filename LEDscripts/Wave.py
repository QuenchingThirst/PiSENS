from sense_hat import SenseHat
import time, math

sense = SenseHat()
sense.clear()

# Define water colors (dark → light blues)
DARK_BLUE = (0, 0, 64)
BLUE      = (0, 0, 128)
LIGHT_BLUE = (0, 128, 255)
WHITE     = (200, 200, 255)  # for foam/highlights

def ocean_wave(speed=0.1, wavelength=2.5, amplitude=2.5):
    """Animate an ocean-like wave filling the Sense HAT LED matrix"""
    t = 0
    while True:
        frame = []
        for y in range(8):
            for x in range(8):
                # Compute wave height at column x
                wave_y = int(3.5 + amplitude * math.sin((x / wavelength) + t))

                if y >= wave_y:
                    # Under the wave → water body
                    if y > wave_y + 2:
                        frame.append(DARK_BLUE)
                    else:
                        frame.append(BLUE)
                elif y == wave_y:
                    # Wave crest
                    frame.append(LIGHT_BLUE if x % 2 == 0 else WHITE)
                else:
                    # Above wave = air (off)
                    frame.append((0, 0, 0))
        sense.set_pixels(frame)
        time.sleep(speed)
        t += 0.5

try:
    ocean_wave(speed=0.15, wavelength=2.5, amplitude=2.5)
except KeyboardInterrupt:
    sense.clear()
