import cv2
import numpy as np

img = cv2.imread('pozdravlyayem_mask.png', cv2.IMREAD_GRAYSCALE)
# Smooth slightly with gaussian to avoid pixel staircase
blurred = cv2.GaussianBlur(img, (3, 3), 0)
_, thresh = cv2.threshold(blurred, 127, 255, cv2.THRESH_BINARY)

contours, hierarchy = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_TC89_L1)

h, w = thresh.shape
paths = []
for i, cnt in enumerate(contours):
    if cv2.contourArea(cnt) < 15:
        continue
    pts = cnt.reshape(-1, 2)
    d = f"M {pts[0][0]} {pts[0][1]} "
    for pt in pts[1:]:
        d += f"L {pt[0]} {pt[1]} "
    d += "Z"
    paths.append(d)

joined_d = " ".join(paths)
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" fill="#ffffff">\n  <path d="{joined_d}" fill-rule="evenodd"/>\n</svg>'

with open('assets/images/pozdravlyayem_vector.svg', 'w', encoding='utf-8') as f:
    f.write(svg)

print('Generated assets/images/pozdravlyayem_vector.svg')
