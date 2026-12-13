import cv2
import numpy as np

# Load original crop
mask = cv2.imread('c:/Users/TurboMan/Desktop/Svadba/timing_curve_mask.png')
h, w, _ = mask.shape

# Let's inspect the exact path in media_1795431710576_f38a552d.jpg
# In timing_curve_mask.png:
# Entrance line: enters from right edge around y=125, curves left-up to (x=285, y=75), loops over 'Of the day' to the top (x=335, y=55) and loops around it!
# Wait, let's see how contour 0 and 1 look when drawn:
cv2.drawContours(mask, [cv2.findContours(cv2.imread('c:/Users/TurboMan/Desktop/Svadba/timing_curve_mask.png', 0), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)[0][0]], -1, (0, 255, 0), 2)
cv2.imwrite('c:/Users/TurboMan/Desktop/Svadba/contour_debug.png', mask)
print('Saved contour_debug.png')
