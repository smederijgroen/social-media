# python3 vakantiepost.py: maakt beelden/vakantie-post.jpg (1080x1350), kleinere koffer zodat de kop vrij blijft
import numpy as np
from PIL import Image
S, Y = .76, -42
im = Image.open("beelden/vakantie.jpg").convert("RGB"); w, h = int(1080 * S), int(1920 * S)
a = np.asarray(im.resize((w, h), Image.LANCZOS)); l = (1080 - w) // 2
a = np.pad(a, ((0, 0), (l, 1080 - w - l), (0, 0)), "edge")[-Y:-Y + 1350]
Image.fromarray(a).save("beelden/vakantie-post.jpg", quality=95)
