from http.client import MOVED_PERMANENTLY
from token import AMPER
from sense_hat import SenseHat
import time, math

sense = SenseHat()
sense.clear()

# define water colors 
DARK_BLUE  = (0, 0, 64)
BLUE       = (0, 0, 128)
LIGHT_BLUE = (0, 128, 255)
WHITE      = (200, 200, 255)  # used for wave foam/highlights

MOVE_SPEED = 0.1
WAVE_LENGTH = 2.5
AMPLITUDE = 2.5

def ocean_wave(speed=MOVE_SPEED, wavelength=WAVE_LENGTH, amplitude=AMPLITUDE):
    """Generates an 8x8 animation of a wave."""
    wave_gain = 0

    while True:
        frame = [] # create a frame using 8x8 grid data
        for y in range(8):
            for x in range(8):
                # compute wave height at column x using amplitude and wavelength
                wave_y = int(3.5 + amplitude * math.sin((x / wavelength) + wave_gain))

                if y >= wave_y:
                    # set water under wave head (wave body) to a darker shade of blue
                    if y > wave_y + 2:
                        frame.append(DARK_BLUE)
                    # otherwise keep water medium blue (wave body)
                    else: 
                        frame.append(BLUE)
                elif y == wave_y:
                    # set pixels at wave crest to lighter blue
                    frame.append(LIGHT_BLUE if x % 2 == 0 else WHITE)
                else:
                    # pixels above wave crest set to clear
                    frame.append((0, 0, 0))
        sense.set_pixels(frame)
        time.sleep(speed)
        wave_gain += 0.5 # increase gain of wave after each increment

try:
    ocean_wave(speed=0.15, wavelength=2.5, amplitude=2.5)
except KeyboardInterrupt:
    sense.clear()
