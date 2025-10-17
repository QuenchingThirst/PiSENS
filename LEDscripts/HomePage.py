from sense_hat import SenseHat
import time, random

sense = SenseHat()

# colour palette
B       = (0, 0, 255) # blue sky 
G       = (0, 255, 0) # grass green
O       = (187, 64, 36) # brick (using O so no doubled characters)
CLOUD_1 = (240, 240, 240) # cloud shade 1
CLOUD_2 = (220, 220, 220) # cloud shade 2 

# base shape layout of house in grid format
house_grid = [
    B, B, B, O, O, B, B, B,
    B, B, O, O, O, O, B, B,
    B, O, O, O, O, O, O, B,
    O, O, O, O, O, O, O, O,
    B, B, O, O, O, O, B, B,
    B, B, O, O, O, O, B, B,
    G, G, O, O, O, O, G, G,
    G, G, G, G, G, G, G, G
]

def grid2Array(pixels):
    """Convert a grid of 64 pixels into an 8×8 2D array."""
    return [pixels[i*8:(i+1)*8] for i in range(8)]

# applies the grid to array function on the base shape of the house
house_2d = grid2Array(house_grid)

# pixel coordinate offsets to add variance to glad formations
CLOUD_SHAPES = [
    [(0,0), (1,0), (2,0), (1,1)], # small puff
    [(0,0), (1,0), (2,0), (3,0), (1,1), (2,1)] # larger puff
]

# setup constants
SPAWN_FRAMES_RANGE = (35, 90)   # random frames between clouds with range 35 -> 90
FRAME_DELAY = 0.05              # seconds per frame effective polling rate of 20HZ
SKY_ROWS = {0,1,2,3,4,5}        # rows considered sky

def draw_frame(base_2d, cloud_pixels=None):
    """Generate a pixel array frame by combining house array and cloud overlay."""
    flat = []
    for y in range(8):
        for x in range(8):
            col = base_2d[y][x]
            # only generate clouds on pixels that aren't the house
            if cloud_pixels and (x, y) in cloud_pixels and base_2d[y][x] == B:
                col = cloud_pixels[(x, y)]
            flat.append(col)
    sense.set_pixels(flat)

def main():
    """Main loop handling cloud creation, random movement and scene updates."""
    # initial cloud vars
    cloud_active = False
    cloud_x = -1
    cloud_y = 1
    cloud_shape = []
    frames_until_spawn = random.randint(*SPAWN_FRAMES_RANGE)

    while True:
        cloud_overlay = None

        if cloud_active:
            # build pixel map for the current cloud position
            cloud_overlay = {}
            for (dx, dy) in cloud_shape:
                x = cloud_x + dx
                y = cloud_y + dy
                if 0 <= x < 8 and 0 <= y < 8 and y in SKY_ROWS:
                    # alternate between two whites shades to give random texturing
                    cloud_overlay[(x, y)] = CLOUD_1 if (x + y) % 2 == 0 else CLOUD_2

            # move cloud horizontally through LED matrix
            cloud_x += 1

            # check if a cloud has fully moved from right to left, reset grid and scheduele next cloud
            max_dx = max(p[0] for p in cloud_shape) if cloud_shape else 0
            if cloud_x - max_dx > 7:
                cloud_active = False
                frames_until_spawn = random.randint(*SPAWN_FRAMES_RANGE)
        else:
            # countdown until the next cloud spawns
            frames_until_spawn -= 1
            if frames_until_spawn <= 0:
                cloud_active = True
                cloud_shape = random.choice(CLOUD_SHAPES)
                cloud_y = random.choice([0, 1, 2]) # randomize cloud vertical height
                # start just off the left edge so it glides smoothly into frame
                min_dx = min(p[0] for p in cloud_shape)
                cloud_x = -min_dx - 1
        
        # update display after all calculations
        draw_frame(house_2d, cloud_overlay)
        time.sleep(FRAME_DELAY)

try:
    main()
except KeyboardInterrupt:
    sense.clear()
