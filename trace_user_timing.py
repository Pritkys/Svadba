from PIL import Image, ImageDraw

# Create image representing mobile viewport 390x844
im = Image.new('RGB', (390, 844), (253, 252, 249))
draw = ImageDraw.Draw(im)

def bezier_point(p0, p1, p2, p3, t):
    return (
        (1-t)**3 * p0 + 3*(1-t)**2 * t * p1 + 3*(1-t) * t**2 * p2 + t**3 * p3
    )

# 1. Timing ribbon matching the user's red marker on media_1795434470089_b7b213af.jpg:
# Screen width 390.
# Top: enters from right edge at (395, 230), curves left over 'Of the day' at (195, 220),
# sweeps out to left edge at (15, 360) and (15, 450),
# then sweeps from left arc below 18:30 at (30, 520),
# sweeps down-right across (180, 580) and exits right edge at (395, 630)!

timing_curves = [
    # Top entrance from right edge
    ((395, 260), (330, 270), (280, 240), (250, 225)),
    # Loop over Of the day
    ((250, 225), (280, 210), (285, 215), (270, 215)),
    ((270, 215), (230, 205), (160, 215), (100, 250)),
    # Out to left edge around 18:00
    ((100, 250), (30, 300), (10, 360), (12, 430)),
    # Around 18:30
    ((12, 430), (15, 490), (35, 530), (80, 555)),
    # The user's red stroke! Sweeping across under 18:30 towards right edge
    ((80, 555), (160, 590), (280, 615), (395, 625))
]

for c in timing_curves:
    pts = []
    for step in range(50):
        t = step / 49.0
        x = bezier_point(c[0][0], c[1][0], c[2][0], c[3][0], t)
        y = bezier_point(c[0][1], c[1][1], c[2][1], c[3][1], t)
        pts.append((x, y))
    for i in range(len(pts)-1):
        draw.line([pts[i], pts[i+1]], fill=(168, 32, 41), width=2)

im.save('c:/Users/TurboMan/Desktop/Svadba/test_timing_user_style.png')
print('Saved test_timing_user_style.png')
