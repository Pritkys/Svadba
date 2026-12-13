from PIL import Image, ImageDraw

im = Image.new('RGB', (450, 150), (253, 252, 249))
draw = ImageDraw.Draw(im)

def bezier_point(p0, p1, p2, p3, t):
    return (
        (1-t)**3 * p0 + 3*(1-t)**2 * t * p1 + 3*(1-t) * t**2 * p2 + t**3 * p3
    )

# Smooth, symmetrical ribbon loop:
# Left tip at (45, 75)
# Crossing at (355, 75)
# Upper right tail at (425, 105)
# Lower right tail coming from (425, 45)

curves = [
    # 1. Upper right tail enters at (425, 45), goes down-left through intersection (355, 75)
    ((425, 45), (395, 60), (375, 70), (355, 75)),
    # 2. Continues down into bottom belly to left apex (45, 75)
    ((355, 75), (325, 85), (280, 112), (200, 112)),
    ((200, 112), (110, 112), (45, 98), (45, 75)),
    # 3. Loops around left apex to top belly
    ((45, 75), (45, 52), (110, 38), (200, 38)),
    ((200, 38), (280, 38), (325, 65), (355, 75)),
    # 4. Continues up-right to exit at (425, 105)
    ((355, 75), (375, 80), (395, 90), (425, 105))
]

for c in curves:
    pts = []
    for step in range(50):
        t = step / 49.0
        x = bezier_point(c[0][0], c[1][0], c[2][0], c[3][0], t)
        y = bezier_point(c[0][1], c[1][1], c[2][1], c[3][1], t)
        pts.append((x, y))
    for i in range(len(pts)-1):
        draw.line([pts[i], pts[i+1]], fill=(168, 32, 41), width=2)

im.save('c:/Users/TurboMan/Desktop/Svadba/smooth_seeyou.png')
print('Saved smooth_seeyou.png')
