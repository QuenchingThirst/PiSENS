from sense_hat import SenseHat
import time, random

sense = SenseHat()

# Colors
B       = (0, 0, 255)        # blue sky (same as your original)
G       = (0, 255, 0)        # grass
O   = (187, 64, 36)      # house Os
CLOUD_1 = (240, 240, 240)    # cloud color 1
CLOUD_2 = (220, 220, 220)    # cloud color 2 (adds a tiny bit of texture)

# Original house layout, with O instead of W
house = [
    B, B, B, O, O, B, B, B,
    B, B, O, O, O, O, B, B,
    B, O, O, O, O, O, O, B,
    O, O, O, O, O, O, O, O,
    B, B, O, O, O, O, B, B,
    B, B, O, O, O, O, B, B,
    G, G, O, O, O, O, G, G,
    G, G, G, G, G, G, G, G
]

# Convert to 2D for easy overlay math
def as_2d(pixels):
    return [pixels[i*8:(i+1)*8] for i in range(8)]

house_2d = as_2d(house)

def idx(x, y): return y*8 + x

# Cloud config
CLOUD_SHAPES = [
    [(0,0), (1,0), (2,0), (1,1)],              # small puff
    [(0,0), (1,0), (2,0), (3,0), (1,1), (2,1)] # slightly larger
]
SPAWN_FRAMES_RANGE = (35, 90)   # frames between clouds (random)
FRAME_DELAY = 0.05              # seconds per frame
SKY_ROWS = {0,1,2,3,4,5}        # rows considered "sky"

def draw_frame(base_2d, cloud_pixels=None):
    """Compose one frame from base house + optional cloud overlay."""
    flat = []
    for y in range(8):
        for x in range(8):
            col = base_2d[y][x]
            # Overlay cloud *only* on sky pixels so it doesn't cover the house
            if cloud_pixels and (x, y) in cloud_pixels and base_2d[y][x] == B:
                col = cloud_pixels[(x, y)]
            flat.append(col)
    sense.set_pixels(flat)

def main():
    # Cloud state
    cloud_active = False
    cloud_x = -1
    cloud_y = 1
    cloud_shape = []
    frames_until_spawn = random.randint(*SPAWN_FRAMES_RANGE)

    while True:
        cloud_overlay = None

        if cloud_active:
            # Build cloud pixel map at current position
            cloud_overlay = {}
            for (dx, dy) in cloud_shape:
                x = cloud_x + dx
                y = cloud_y + dy
                if 0 <= x < 8 and 0 <= y < 8 and y in SKY_ROWS:
                    # slight texture: mix two near-white shades
                    cloud_overlay[(x, y)] = CLOUD_1 if (x + y) % 2 == 0 else CLOUD_2

            # Advance cloud
            cloud_x += 1

            # If it has fully left the screen, stop and schedule the next spawn
            max_dx = max(p[0] for p in cloud_shape) if cloud_shape else 0
            if cloud_x - max_dx > 7:
                cloud_active = False
                frames_until_spawn = random.randint(*SPAWN_FRAMES_RANGE)
        else:
            # Countdown to next cloud
            frames_until_spawn -= 1
            if frames_until_spawn <= 0:
                cloud_active = True
                cloud_shape = random.choice(CLOUD_SHAPES)
                cloud_y = random.choice([0, 1, 2])       # cloud height (top rows)
                # start just off the left edge so it glides in
                min_dx = min(p[0] for p in cloud_shape)
                cloud_x = -min_dx - 1

        draw_frame(house_2d, cloud_overlay)
        time.sleep(FRAME_DELAY)

try:
    main()
except KeyboardInterrupt:
    sense.clear()
