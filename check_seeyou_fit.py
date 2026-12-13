from PIL import Image, ImageDraw

base = Image.open('c:/Users/TurboMan/Desktop/Svadba/ref_temp/Пожелания к сайту-пригласительному/До скорой встречи.png').convert('RGB')
draw = ImageDraw.Draw(base)

def bezier_point(p0, p1, p2, p3, t):
    return (
        (1-t)**3 * p0 + 3*(1-t)**2 * t * p1 + 3*(1-t) * t**2 * p2 + t**3 * p3
    )

# Upper line: (434, 49) -> (380, 85) -> (200, 55) -> (55, 75)
# Lower line: (55, 75) -> (200, 124) -> (380, 85) -> (434, 105)
curves = [
    # Top entrance from right to left apex
    ((434, 49), (395, 70), (280, 52), (160, 54)),
    ((160, 54), (100, 56), (55, 65), (55, 75)),
    # Apex around to bottom
    ((55, 75), (55, 85), (100, 115), (160, 120)),
    ((160, 120), (240, 126), (340, 105), (380, 85)),
    ((380, 85), (400, 75), (415, 90), (434, 105))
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

base.save('c:/Users/TurboMan/Desktop/Svadba/test_seeyou_fit.png')
print('See you fit saved.')
