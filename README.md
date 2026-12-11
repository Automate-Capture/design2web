# Design2Web

Design2Web turns a PNG or JPG mockup of a web page into one HTML file with embedded CSS, by checking the image for a header, a sidebar and a footer and copying their colours.

**Status.** An experimental implementation, run from a source checkout. It uses fixed brightness rules, no trained model. The repository has `pytest` tests; it records no accuracy measurement and no comparison against real design mockups.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](pyproject.toml)
[Documentation](https://automate-capture.github.io/design2web/)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/figures/pipeline-dark.svg">
    <img src="docs/assets/figures/pipeline-light.svg" alt="One 800 by 600 mockup with a navy header, a dark sidebar, a light content area and a grey footer goes through five stages: load the image, find the header, sidebar and footer bands by brightness, pick a dominant colour per region, and write one index.html whose CSS gives the header and footer 15 percent of the height, the sidebar 25 percent of the width, and each region its colour." width="820">
  </picture>
</p>

A designer hands over a flat picture; someone has to rebuild it as markup. Design2Web does the first rough step. It looks at three fixed bands of the image (the top 15%, the left 25% and the bottom 15%) and keeps a band when its average brightness differs from the whole image's by more than 15% of that average. It then reads three dominant colours per region with k-means and writes an `index.html` of empty `div` elements (`header`, `sidebar`, `content`, `footer`) with Flexbox CSS and those background colours. The text colour is white or black, chosen from the background's luminance.

It does not read text, images, buttons or any element inside a region, and it writes no JavaScript. The band sizes in the output are the fixed fractions, not measured edges.

**Part of a small set.** The region dictionary `detect_layout_regions` returns (`header`, `sidebar`, `content`, `footer`, each `{x, y, width, height}` or `None`) is the format the related repositories use:
[design-genai](https://github.com/Automate-Capture/design-genai) generates region dictionaries with a small network and calls `generate_html_structure` and `generate_css` by the names defined here (it expects them in a `sources/` folder it does not ship);
[design-loop-ai](https://github.com/Automate-Capture/design-loop-ai) loads the same two functions to render the pages it scores;
[webgenai](https://github.com/Automate-Capture/webgenai) trains a classifier that returns the same dictionary and keeps a copy of this repository's `layout_detector.py` and `types.py` to compare against.

## Install

The repository is not on PyPI and has no installable package: its modules sit at the top level of the checkout. Clone it and install the three dependencies (NumPy, Pillow, scikit-learn):

```bash
git clone https://github.com/Automate-Capture/design2web.git
pip install -r design2web/requirements.txt
```

`requirements.txt` also lists `pytest`. Python 3.10 or later.

The repository's `types.py` has the same name as the standard library's `types` module. Python breaks if the checkout is the first place it looks for imports (the current directory, or `sys.path.insert(0, ...)`). Add the checkout to the **end** of the path, as below, and run your script from a different directory.

## Try it

This draws an 800 x 600 test mockup with Pillow and converts it. Save it outside the checkout, for example as `try_design2web.py`, and set `CHECKOUT` to where you cloned the repository.

```python
import sys

import numpy as np
from PIL import Image

CHECKOUT = "/path/to/design2web"
sys.path.append(CHECKOUT)  # append, never insert at 0 (see Install)

from main import convert_design

pixels = np.full((600, 800, 3), 235, dtype=np.uint8)   # light content area
pixels[:90] = (30, 40, 90)                              # navy header
pixels[510:] = (60, 60, 60)                             # grey footer
pixels[90:510, :200] = (20, 30, 60)                     # dark sidebar
Image.fromarray(pixels).save("mockup.png")

print(convert_design("mockup.png"))
```

It prints the absolute path of `output/index.html` (the folder is created in the current directory). The file's `<body>` is:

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

and its CSS gives `.header` and `.footer` `height: 15.0vh`, `.sidebar` `width: 25.0vw`, and the backgrounds `rgb(30, 40, 90)`, `rgb(20, 30, 60)`, `rgb(235, 235, 235)` and `rgb(60, 60, 60)`. (This output is from one run of the code on the test image; that run is not recorded in the repository.) Open the file in a browser to see four coloured blocks.

The stages can be called one by one:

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

For the test image above, `regions` is `{'header': {'x': 0, 'y': 0, 'width': 800, 'height': 90}, 'sidebar': {'x': 0, 'y': 0, 'width': 200, 'height': 600}, 'content': {'x': 200, 'y': 90, 'width': 600, 'height': 420}, 'footer': {'x': 0, 'y': 510, 'width': 800, 'height': 90}}`. A sidebar that is close to the average brightness (a light grey on a light page, for example) is not detected: the band check is the only test.

## Reference

### API

| Function | Returns |
|---|---|
| `main.convert_design(image_path)` | Absolute path of `./output/index.html`. Raises `FileNotFoundError` or `ValueError` for a bad image, `DesignToHTMLError` for a later stage |
| `image_loader.load_image(path)` | RGB array, shape `(H, W, 3)`, `uint8`. PNG or JPG only, 200 to 2000 px on each side |
| `layout_detector.detect_layout_regions(image)` | `{'header', 'sidebar', 'content', 'footer'}`, each `None` or `{'x', 'y', 'width', 'height'}` |
| `color_extractor.extract_colors(image, regions)` | Region name to three RGB tuples (k-means, `random_state=42`), for detected regions only |
| `html_generator.generate_html_structure(regions)` | HTML string with empty region `div`s |
| `html_generator.generate_css(regions, colors, image_width, image_height)` | CSS string; the first colour of each region is its background |
| `output_writer.write_output(html_content, output_dir="./output")` | Checks the HTML parses, writes `index.html`, returns its absolute path |
| `types.py` | `DesignToHTMLError` and its subclasses, one per stage |

### Repository layout

```
main.py              convert_design and the stage order
image_loader.py      load and validate the image
layout_detector.py   brightness bands to regions
color_extractor.py   k-means colours per region
html_generator.py    region div structure and CSS
output_writer.py     validate and write index.html
types.py             exception classes
tests/               pytest tests and image fixtures
docs/                MkDocs site source
paper/               write-up (see below)
docs/assets/figures/ the figure above, and src/figures.py that rebuilds it
```

### The paper in this repository

`paper/Design2Web-Young2026.pdf` (source `paper/main.tex`) is the organisation's write-up of this project. It describes a tool that reads a JSON design specification and writes HTML, CSS and JavaScript. The code in this repository does not do that: it reads an image and writes HTML and CSS, as the project's own [research page](docs/research.md) describes. Treat the code, not the abstract, as what is implemented. This is one of the organisation's experimental implementations; published code alone does not establish independent reproduction or production readiness.

## Licence

MIT. See [LICENSE](LICENSE).
