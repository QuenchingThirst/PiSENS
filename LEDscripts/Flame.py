from sense_hat import SenseHat
from time import sleep
import random

sense = SenseHat()

# colour palette
BLACK   = [0, 0, 0]
RED     = [255, 40, 0]
ORANGE  = [255, 100, 0]
YELLOW  = [255, 200, 0]
WHITE   = [255, 255, 200]  

def flicker(colour, variance=50):
    """Varies the given colour within a range of 50 to randomly brighten or dim to appear flickering."""
    flicker = random.randint(-variance, variance)
    return [max(0, min(255, x + flicker)) for x in colour]

def flame_pattern():
    """Sets the base shape layout for the flame pattern. 3 = YELLOW, 2 = ORANGE, 1 = RED."""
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
    # loops through all 64 within the grid
    for y in range(8):
        for x in range(8):
            value = base_shape[y][x] 

            # applies random colour softening to flame edges
            if value != 0 and random.random() < 0.08:
                value = max(1, value - 1)  

            # uses the values in base_shape to pick a coloured pixel at random and flicker it
            if value == 1:
                pixels.append(flicker(RED, 30))
            elif value == 2:
                pixels.append(flicker(ORANGE, 40))
            elif value == 3:
                pixels.append(flicker(YELLOW, 60))
            else:
                # background also valid to be picked and flickered if random does not choose coloured pixel
                if random.random() < 0.05:
                    pixels.append(flicker(RED, 20))
                else:
                    pixels.append(BLACK)

            # occasionaly replace a top row pixel with a white pixel to mimic sparks in flames
            if y < 3 and random.random() < 0.02:
                pixels[-1] = WHITE

    # update grid of pixels after applying variance functions
    return pixels

try:
    while True:
        # regenerate LED matrix with new pixel grid at an update rate of every 0.08s 
        # effective rate of 12.5HZ , values higher are prone to lag / distortions
        sense.set_pixels(flame_pattern())
        sleep(0.08)  
except KeyboardInterrupt:
    sense.clear()
