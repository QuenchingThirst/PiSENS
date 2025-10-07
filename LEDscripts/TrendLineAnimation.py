from sense_hat import SenseHat
import time, random

sense = SenseHat()
sense.clear()

BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED   = (255, 0, 0)

def draw_line(points, color):
    """Draw line with cutoff (no wrap, just hide off-screen values)."""
    frame = [BLACK] * 64
    for x, y in enumerate(points):
        if 0 <= y < 8:  # only draw if inside visible matrix
            frame[y * 8 + x] = color
    sense.set_pixels(frame)

def scroll_trend(start_up=True, delay=0.2):
    """Scroll a continuous trend line with infinite y-axis illusion."""
    y_values = [4] * 8  # start around middle
    going_up = start_up

    while True:
        last_y = y_values[-1]
        step = random.choice([-1, 0, 1])  # jagged variation

        # Move line up or down freely (not clamped)
        if going_up:
            new_y = last_y - 1 + step
        else:
            new_y = last_y + 1 + step

        # Update list
        y_values.pop(0)
        y_values.append(new_y)

        # Pick color depending on direction
        color = GREEN if going_up else RED
        draw_line(y_values, color)

        # Flip direction when going fully off-screen
        if new_y < -1:   # left display top
            going_up = False
        elif new_y > 8: # left display bottom
            going_up = True

        time.sleep(delay)

try:
    scroll_trend(start_up=True, delay=0.15)
except KeyboardInterrupt:
    sense.clear()
