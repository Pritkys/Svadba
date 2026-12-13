from PIL import Image, ImageDraw

im = Image.new('RGB', (390, 150), (253, 252, 249))
draw = ImageDraw.Draw(im)

def bezier_point(p0, p1, p2, p3, t):
    return (
        (1-t)**3 * p0 + 3*(1-t)**2 * t * p1 + 3*(1-t) * t**2 * p2 + t**3 * p3
    )

# Exact viewBox 0 0 390 150
# Left apex: (20, 75)
# Oval center: (145, 75)
# Crossing: (270, 75)
# Right tails: (395, 20) and (395, 130)

curves = [
    # Top entrance from far right edge (395, 20) to crossing (270, 75)
    ((395, 20), (350, 45), (305, 65), (270, 75)),
    # Bottom belly
    ((270, 75), (230, 95), (180, 115), (145, 115)),
    ((145, 115), (80, 115), (20, 100), (20, 75)),
    # Top belly
    ((20, 75), (20, 50), (80, 35), (145, 35)),
    ((145, 35), (180, 35), (230, 55), (270, 75)),
    # Bottom exit to far right edge (395, 130)
    ((270, 75), (305, 85), (350, 105), (395, 130))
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

# Draw text position box around (145, 75)
draw.rectangle([145 - 95, 75 - 20, 145 + 95, 75 + 20], outline=(0, 128, 255))

im.save('c:/Users/TurboMan/Desktop/Svadba/perfect_seeyou.png')
print('Saved perfect_seeyou.png')
