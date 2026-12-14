import os

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8', newline='') as f:
    f.write("I counted Rizky text 'on my way' 63 times from his pillow; tonight at 9 percent, I finally died before he did.")
os.chmod('/output/entry.txt', 0o644)
