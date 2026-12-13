from PIL import Image, ImageDraw
import numpy as np

# Load original crop
base = Image.open('c:/Users/TurboMan/Desktop/Svadba/timing_curve_mask.png').convert('RGB')
draw = ImageDraw.Draw(base)

# Path definition in cubic beziers:
# P0 -> C1, C2, P1
# Let's test points
def bezier_point(p0, p1, p2, p3, t):
    return (
        (1-t)**3 * p0 + 3*(1-t)**2 * t * p1 + 3*(1-t) * t**2 * p2 + t**3 * p3
    )

curves = [
    # 1. Entrance from right (460, 125) curving to loop at (285, 80)
    ((460, 125), (380, 135), (320, 115), (285, 80)),
    # 2. Loop around 'Of the day' to top-left of 'Of the day' (170, 65)
    ((285, 80), (275, 45), (345, 45), (330, 52)), # tip
    # Loop over top to left:
    ((330, 52), (310, 44), (230, 46), (170, 65)),
    # 3. From top left sweeping out to left edge (63, 210)
    ((170, 65), (115, 85), (55, 140), (63, 210)),
    # 4. Sweeping from left edge around bottom right to (460, 402)
    ((63, 210), (70, 290), (135, 340), (230, 365)),
    ((230, 365), (320, 390), (400, 398), (460, 402))
]

# Draw simulated curve
for c in curves:
    pts = []
    for step in range(50):
        t = step / 49.0
        x = bezier_point(c[0][0], c[1][0], c[2][0], c[3][0], t)
        y = bezier_point(c[0][1], c[1][1], c[2][1], c[3][1], t)
        pts.append((x, y))
    for i in range(len(pts)-1):
        draw.line([pts[i], pts[i+1]], fill=(0, 255, 255), width=2)

base.save('c:/Users/TurboMan/Desktop/Svadba/simulated_curve_check.png')
print('Saved simulated_curve_check.png')
