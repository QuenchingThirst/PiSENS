from sense_hat import SenseHat
import time, random

sense = SenseHat()
sense.clear()

# colour palette
BLACK       = (0, 0, 0)
DARK_BLUE   = (0, 0, 128)
BLUE        = (0, 128, 255)
LIGHT_BLUE  = (150, 200, 255)
WHITE       = (255, 255, 255)

GRID_SIZE = 8
FRAME_DELAY = 0.08          # seconds per frame (~12.5 Hz refresh rate)
RAINDROP_DENSITY = 0.35     # chance of new raindrop per column each frame
LIGHTNING_CHANCE = 0.03     # probability of flash per frame
WIND_CHANCE = 0.1           # probability of sideways gust per frame

def thunderstorm(speed=FRAME_DELAY, density=RAINDROP_DENSITY, lightning_chance=LIGHTNING_CHANCE, wind_chance=WIND_CHANCE):
    """Generates an animated 8x8 grid-based thunderstorm."""
    # create 8x8 grid initializing with all black pixels
    pixels = [[BLACK for _ in range(8)] for _ in range(8)]

    wind_direction = 0  # 0 = no wind, -1 = move left, +1 = move right

    while True:
        # each frame randomly generate a value then compare that value to wind_change
        if random.random() < wind_chance:
            wind_direction = random.choice([-1, 1])
        else:
            wind_direction = 0

        # move rain down each frame
        for y in range(7, 0, -1):
            for x in range(8):
                dx = x + wind_direction
                if 0 <= dx < 8:
                    pixels[y][dx] = pixels[y-1][x]
                pixels[y][x] = BLACK if not (0 <= dx < 8) else pixels[y][dx]

        # randomly generate new rain drops from grid top, otherwise keep pixels black
        for x in range(8):
            if random.random() < density:
                pixels[0][x] = random.choice([DARK_BLUE, BLUE, LIGHT_BLUE])
            else:
                pixels[0][x] = BLACK

        # each frame randomly generate a value then compare that to lightning_chance
        if random.random() < lightning_chance: # if less than lightning_chance flash entire grid white
            flash_color = WHITE
            sense.set_pixels([flash_color] * 64)
            time.sleep(0.1)  # 100ms flash, rain continues at next frame update when done
         
        # convert pixel grid to frame data, feed data to sense hat pixels
        frame = [pixels[y][x] for y in range(8) for x in range(8)]
        sense.set_pixels(frame)

        time.sleep(speed)

try:
    thunderstorm(speed=0.08, density=0.35, lightning_chance=0.03, wind_chance=0.1)
except KeyboardInterrupt:
    sense.clear()
