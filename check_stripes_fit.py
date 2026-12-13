from PIL import Image, ImageDraw

base = Image.open('c:/Users/TurboMan/Desktop/Svadba/ref_temp/Пожелания к сайту-пригласительному/Полоски.png').convert('RGB')
draw = ImageDraw.Draw(base)

def bezier_point(p0, p1, p2, p3, t):
    return (
        (1-t)**3 * p0 + 3*(1-t)**2 * t * p1 + 3*(1-t) * t**2 * p2 + t**3 * p3
    )

curves = [
    # M 0 65 C 130 35, 250 8, 325 4
    ((0, 65), (130, 35), (250, 8), (325, 4)),
    # C 350 3, 345 35, 305 60
    ((325, 4), (350, 3), (345, 35), (305, 60)),
    # C 275 80, 285 88, 325 87
    ((305, 60), (275, 80), (285, 88), (325, 87)),
    # C 365 86, 400 83, 436 78
    ((325, 87), (365, 86), (400, 83), (436, 78))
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

base.save('c:/Users/TurboMan/Desktop/Svadba/test_stripes_fit.png')
print('Stripes fit saved.')
