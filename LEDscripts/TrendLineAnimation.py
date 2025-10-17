from sense_hat import SenseHat
import time, random

sense = SenseHat()
sense.clear()

# colour palette
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED   = (255, 0, 0)

def draw_line(points, colour):
    """Draw trendline with cutoff (no wrap, hide off-screen values)."""
    frame = [BLACK] * 64 # initialize frame with all black pixels
    for x, y in enumerate(points):
        if 0 <= y < 8:  # only draw if values fall inside visible matrix
            frame[y * 8 + x] = colour
    sense.set_pixels(frame)

def scroll_trend(scrolling_up = True, delay = 0.2):
    """Scroll the trend line continuosly along an infinite y-axis."""
    y_values = [4] * 8  # start at grid center
    scroll_direction = scrolling_up

    while True:
        y = y_values[-1]
        step = random.choice([-1, 0, 1])  # step line jaggedly

        # move line up or down freely (unclamped value)
        if scroll_direction:
            dy = y - 1 + step
        else:
            dy = y + 1 + step

        # update list
        y_values.pop(0)
        y_values.append(dy)

        # draw line as green if scrolling up (readings increasing) or red if scrolling down (readings decreasing)
        color = GREEN if scroll_direction else RED
        draw_line(y_values, color)

        # flip direction once fully off display
        if dy < -1:   # left display top
            scroll_direction = False
        elif dy > 8: # left display bottom
            scroll_direction = True

        time.sleep(delay)

try:
    scroll_trend(scrolling_up=True, delay=0.15)
except KeyboardInterrupt:
    sense.clear()
