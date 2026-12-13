from PIL import Image
import numpy as np

im = Image.open('c:/Users/TurboMan/Desktop/Svadba/ref_temp/Пожелания к сайту-пригласительному/До скорой встречи.png').convert('RGB')
arr = np.array(im)
h, w, _ = arr.shape
print(f'See you size: {w}x{h}')

mask = (arr[:, :, 0] > 100) & (arr[:, :, 0] - arr[:, :, 1] > 30)
coords = np.argwhere(mask)
print(f'Found {len(coords)} red pixels in see you')

import pandas as pd
df = pd.DataFrame(coords, columns=['y', 'x']).sort_values('x')
print('Min x:', df['x'].min(), 'Max x:', df['x'].max())
print('Min y:', df['y'].min(), 'Max y:', df['y'].max())

for x_val in range(10, w, 30):
    sub = df[(df['x'] >= x_val - 5) & (df['x'] <= x_val + 5)]
    if not sub.empty:
        y_pts = sorted(sub['y'].tolist())
        print(f'x={x_val:3d}: y={y_pts}')
