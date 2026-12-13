import urllib.request
import re

url = 'https://wedwed.ru/sitemaker/demo/124010'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
try:
    with urllib.request.urlopen(req, timeout=10) as resp:
        html = resp.read().decode('utf-8', errors='ignore')
        print(f"Fetched {len(html)} bytes from demo URL!")
        with open(r'c:\Users\TurboMan\Desktop\Svadba\demo_page.html', 'w', encoding='utf-8') as out:
            out.write(html)
        css_links = re.findall(r'href=["\']([^"\']+\.css[^"\']*)["\']', html)
        js_links = re.findall(r'src=["\']([^"\']+\.js[^"\']*)["\']', html)
        print("CSS links:", css_links)
        print("JS links:", js_links)
except Exception as e:
    print("Error fetching demo:", e)
