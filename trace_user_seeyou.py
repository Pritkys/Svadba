from PIL import Image, ImageDraw

im = Image.new('RGB', (390, 400), (253, 252, 249))
draw = ImageDraw.Draw(im)

def bezier_point(p0, p1, p2, p3, t):
    return (
        (1-t)**3 * p0 + 3*(1-t)**2 * t * p1 + 3*(1-t) * t**2 * p2 + t**3 * p3
    )

# 'До скорой встречи':
# Loop center around x=160, y=100. Width ~240, height ~70.
# Left apex at (40, 100).
# Crossing at (280, 100).
# From crossing at (280, 100):
# Upper tail shoots UP-RIGHT all the way to right edge: (395, 30)
# Lower tail shoots DOWN-RIGHT all the way to right edge: (395, 170)

seeyou_curves = [
    # Top entrance from far right edge (395, 30) down to crossing (280, 100)
    ((395, 30), (350, 60), (310, 85), (280, 100)),
    # Belly through bottom to left apex (40, 100)
    ((280, 100), (250, 118), (200, 132), (160, 132)),
    ((160, 132), (90, 132), (40, 120), (40, 100)),
    # Loops around apex to top belly
    ((40, 100), (40, 80), (90, 68), (160, 68)),
    ((160, 68), (200, 68), (250, 82), (280, 100)),
    # Exits from crossing down-right to far right edge (395, 170)
    ((280, 100), (310, 115), (350, 140), (395, 170))
]

for c in seeyou_curves:
    pts = []
    for step in range(50):
        t = step / 49.0
        x = bezier_point(c[0][0], c[1][0], c[2][0], c[3][0], t)
        y = bezier_point(c[0][1], c[1][1], c[2][1], c[3][1], t)
        pts.append((x, y))
    for i in range(len(pts)-1):
        draw.line([pts[i], pts[i+1]], fill=(168, 32, 41), width=2)

# Wavy line below it entering from -10 to 400
wavy_pts = [
    ((-10, 260), (100, 255), (240, 275), (310, 275)),
    ((310, 275), (350, 275), (370, 250), (400, 240))
]
for c in [((-10, 260), (120, 250), (260, 280), (320, 280)), ((320, 280), (360, 280), (380, 255), (400, 245))]:
    pts = []
    for step in range(50):
        t = step / 49.0
        x = bezier_point(c[0][0], c[1][0], c[2][0], c[3][0], t)
        y = bezier_point(c[0][1], c[1][1], c[2][1], c[3][1], t)
        pts.append((x, y))
    for i in range(len(pts)-1):
        draw.line([pts[i], pts[i+1]], fill=(168, 32, 41), width=2)

im.save('c:/Users/TurboMan/Desktop/Svadba/test_seeyou_user_style.png')
print('Saved test_seeyou_user_style.png')
