from PIL import Image
import numpy as np

im = Image.open('friends_envelope_crop.png').convert('RGBA')
arr = np.array(im)

# The line on the left is around x: [0, 40], y: [120, 160]
# The line on the right is around x: [250, 420], y: [0, 60]

# Let's inspect the bounding box of the actual envelope body:
# The envelope flap starts at x=38, y=10.
# The right edge of the envelope flap ends at x=413, y=120.

# Let's cleanly erase the line:
# On the left (x < 38): erase non-white
left_mask = np.zeros(arr.shape[:2], dtype=bool)
left_mask[100:160, :40] = True
# If pixel in left_mask is reddish (R>140, G<80, B<80), make it white/transparent:
is_red = (arr[:, :, 0] > 140) & (arr[:, :, 1] < 100) & (arr[:, :, 2] < 100)

arr[left_mask & is_red, :3] = 255
arr[left_mask & is_red, 3] = 0

# On the right (above the envelope flap, y < 50, x > 250):
right_mask = np.zeros(arr.shape[:2], dtype=bool)
# The envelope top edge on the right goes diagonally down from (75, 12) to (413, 118)
# For each x in [250, 420], the envelope is below the diagonal line:
# y_envelope(x) ≈ 12 + (118-12)/(413-75) * (x - 75) ≈ 12 + 0.313 * (x - 75)
for x in range(200, 420):
    y_env = int(12 + 0.313 * (x - 75))
    right_mask[:max(0, y_env - 2), x] = True

arr[right_mask & is_red, :3] = 255
arr[right_mask & is_red, 3] = 0

# Also make the white background transparent so the SVG line behind it shows through!
# White background: R>245, G>245, B>245
# But DO NOT make the white card transparent!
# The white card is inside x: [38, 375], y: [90, 360]
# Only make outer white transparent:
# Flood fill from (0, 0)
from collections import deque
h, w = arr.shape[:2]
visited = np.zeros((h, w), dtype=bool)
queue = deque([(0, 0), (0, w-1), (h-1, 0), (h-1, w-1)])

for sy, sx in queue:
    visited[sy, sx] = True

while queue:
    cy, cx = queue.popleft()
    # Check if this pixel is background (near white R>240, G>240, B>240)
    if arr[cy, cx, 0] > 235 and arr[cy, cx, 1] > 235 and arr[cy, cx, 2] > 235:
        arr[cy, cx, 3] = 0 # Transparent!
        for dy, dx in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            ny, nx = cy + dy, cx + dx
            if 0 <= ny < h and 0 <= nx < w and not visited[ny, nx]:
                visited[ny, nx] = True
                if arr[ny, nx, 0] > 230 and arr[ny, nx, 1] > 230 and arr[ny, nx, 2] > 230:
                    queue.append((ny, nx))

clean_im = Image.fromarray(arr)
clean_im.save('assets/images/envelope_clean.png')
print('Saved assets/images/envelope_clean.png with transparent outer background and no pixelated line!')
