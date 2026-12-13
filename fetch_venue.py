import urllib.request
import re

url = 'https://chefcity55-catering.ru/banquet-hall-iva'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
try:
    with urllib.request.urlopen(req, timeout=10) as resp:
        html = resp.read().decode('utf-8', errors='ignore')
        imgs = re.findall(r'https?://[^\s"\'<>]+\.(?:jpg|jpeg|png|webp)', html)
        # filter out small icons
        unique_imgs = []
        for img in imgs:
            if 'resize' not in img and 'icon' not in img and img not in unique_imgs:
                unique_imgs.append(img)
        print(f"Found {len(unique_imgs)} images on /banquet-hall-iva:")
        for img in unique_imgs:
            print(img)
except Exception as e:
    print('Error:', e)
