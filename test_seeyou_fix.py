from PIL import Image, ImageDraw

# Test on 390 width (mobile)
im_mobile = Image.new('RGB', (390, 160), (253, 252, 249))
draw_m = ImageDraw.Draw(im_mobile)

# Test on 800 width (desktop view of block)
im_desktop = Image.new('RGB', (800, 160), (253, 252, 249))
draw_d = ImageDraw.Draw(im_desktop)

def bezier_point(p0, p1, p2, p3, t):
    return (
        (1-t)**3 * p0 + 3*(1-t)**2 * t * p1 + 3*(1-t) * t**2 * p2 + t**3 * p3
    )

# In a centered container of width 360:
# Left apex: (20, 75)
# Oval center: (160, 75)
# Crossing: (300, 75)
# From crossing, tails extend to (1200, 0) and (1200, 150)

curves = [
    # Top entrance from far right
    ((1200, 10), (550, 45), (380, 68), (300, 75)),
    # Bottom belly
    ((300, 75), (260, 95), (210, 115), (160, 115)),
    ((160, 115), (90, 115), (20, 100), (20, 75)),
    # Top belly
    ((20, 75), (20, 50), (90, 35), (160, 35)),
    ((160, 35), (210, 35), (260, 55), (300, 75)),
    # Bottom exit to far right
    ((300, 75), (380, 82), (550, 105), (1200, 140))
]

for im, draw in [(im_mobile, draw_m), (im_desktop, draw_d)]:
    for c in curves:
        pts = []
        for step in range(60):
            t = step / 59.0
            x = bezier_point(c[0][0], c[1][0], c[2][0], c[3][0], t)
            y = bezier_point(c[0][1], c[1][1], c[2][1], c[3][1], t)
            pts.append((x, y))
        for i in range(len(pts)-1):
            draw.line([pts[i], pts[i+1]], fill=(168, 32, 41), width=2)
    # text box at (160, 75)
    draw.rectangle([160 - 90, 75 - 18, 160 + 90, 75 + 18], outline=(0, 120, 255))

im_mobile.save('c:/Users/TurboMan/Desktop/Svadba/test_mobile_centered.png')
im_desktop.save('c:/Users/TurboMan/Desktop/Svadba/test_desktop_centered.png')
print('Saved test images')
