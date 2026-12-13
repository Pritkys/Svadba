from PIL import Image, ImageDraw

base = Image.open('c:/Users/TurboMan/Desktop/Svadba/timing_curve_mask.png').convert('RGB')
draw = ImageDraw.Draw(base)

def bezier_point(p0, p1, p2, p3, t):
    return (
        (1-t)**3 * p0 + 3*(1-t)**2 * t * p1 + 3*(1-t) * t**2 * p2 + t**3 * p3
    )

# Refined curves
# Look at original:
# Entrance line enters at (460, 130), curves down slightly to (400, 140), then sweeps up-left towards (295, 80),
# then goes up and right around 'Of the day' to (345, 52), loops over top: (320, 43), (230, 45), (170, 60),
# then sweeps out to (60, 200), down to (62, 240), then (120, 335), (220, 368), (350, 395), (460, 404).

curves = [
    # 1. Right entrance
    ((460, 130), (390, 142), (320, 115), (290, 80)),
    # 2. Loop around 'Of the day'
    ((290, 80), (275, 55), (345, 48), (340, 56)),
    # 3. Over top of 'Of the day' leftwards
    ((340, 56), (325, 43), (225, 46), (170, 60)),
    # 4. Out to left edge
    ((170, 60), (110, 80), (52, 145), (60, 210)),
    # 5. Down along left edge and sweeping right
    ((60, 210), (66, 280), (125, 335), (210, 362)),
    # 6. Exiting to bottom right
    ((210, 362), (300, 388), (395, 398), (460, 403))
]

for c in curves:
    pts = []
    for step in range(50):
        t = step / 49.0
        x = bezier_point(c[0][0], c[1][0], c[2][0], c[3][0], t)
        y = bezier_point(c[0][1], c[1][1], c[2][1], c[3][1], t)
        pts.append((x, y))
    for i in range(len(pts)-1):
        draw.line([pts[i], pts[i+1]], fill=(0, 255, 0), width=2)

base.save('c:/Users/TurboMan/Desktop/Svadba/refined_curve_check.png')
print('Refined curve saved.')
