# Quick Start

Install as described in [Installation](installation.md). Save the script below outside the checkout, for example as `try_design2web.py`, and set `CHECKOUT` to where you cloned the repository. It draws an 800 x 600 test mockup with Pillow and converts it.

```python
import sys

import numpy as np
from PIL import Image

CHECKOUT = "/path/to/design2web"
sys.path.append(CHECKOUT)  # append, never insert at 0

from main import convert_design

pixels = np.full((600, 800, 3), 235, dtype=np.uint8)   # light content area
pixels[:90] = (30, 40, 90)                              # navy header
pixels[510:] = (60, 60, 60)                             # grey footer
pixels[90:510, :200] = (20, 30, 60)                     # dark sidebar
Image.fromarray(pixels).save("mockup.png")

print(convert_design("mockup.png"))
```

It prints the absolute path of `output/index.html`; the `output` folder is created in the current directory. The file's `<body>` is:

```html
<div class="container">
    <div class="header"></div>
    <div class="main">
        <div class="sidebar"></div>
        <div class="content"></div>
    </div>
    <div class="footer"></div>
</div>
```

The CSS gives `.header` and `.footer` `height: 15.0vh`, `.sidebar` `width: 25.0vw`, and the backgrounds `rgb(30, 40, 90)`, `rgb(20, 30, 60)`, `rgb(235, 235, 235)` and `rgb(60, 60, 60)`. This output is from one run of the code on the test image. Open the file in a browser to see four coloured blocks.

## Calling the stages one by one

```python
from image_loader import load_image
from layout_detector import detect_layout_regions
from color_extractor import extract_colors
from html_generator import generate_html_structure, generate_css

image = load_image("mockup.png")                 # (H, W, 3) uint8 RGB array
regions = detect_layout_regions(image)           # {'header': {...}, 'sidebar': {...}, ...}
colors = extract_colors(image, regions)          # {'header': [(r, g, b) x 3], ...}
html = generate_html_structure(regions)          # HTML without styles
css = generate_css(regions, colors, image.shape[1], image.shape[0])
```

For the test image, `regions` is `{'header': {'x': 0, 'y': 0, 'width': 800, 'height': 90}, 'sidebar': {'x': 0, 'y': 0, 'width': 200, 'height': 600}, 'content': {'x': 200, 'y': 90, 'width': 600, 'height': 420}, 'footer': {'x': 0, 'y': 510, 'width': 800, 'height': 90}}`.

## Converting several files

`convert_design` always writes `./output/index.html`, so a second call overwrites the first. To keep each result, move the file after each call:

```python
import shutil
from pathlib import Path

from main import convert_design

Path("generated").mkdir(exist_ok=True)
for mockup in sorted(Path("mockups").glob("*.png")):
    result = convert_design(str(mockup))
    shutil.move(result, Path("generated") / f"{mockup.stem}.html")
```
