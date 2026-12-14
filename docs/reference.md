# API Reference

All modules sit at the top level of the checkout; see [Installation](getting-started/installation.md) for the import path.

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

## Example

```python
from image_loader import load_image
from layout_detector import detect_layout_regions
from color_extractor import extract_colors

image = load_image("mockup.png")
regions = detect_layout_regions(image)
colors = extract_colors(image, regions)
print(regions["header"])   # {'height': 90, 'x': 0, 'y': 0, 'width': 800} for the Quick Start image
print(colors["header"])    # [(30, 40, 90), (30, 40, 90), (30, 40, 90)]
```

`extract_colors` takes the whole `regions` dictionary, not one region. There is no `DesignRegion` class and no `generate_html_and_css` function.

## Errors

| Class | Raised by |
|---|---|
| `ImageLoadError` | `load_image` when the file cannot be decoded or has an unexpected shape |
| `LayoutDetectionError` | `detect_layout_regions` |
| `ColorExtractionError` | `extract_colors` |
| `HTMLGenerationError` | `generate_html_structure`, `generate_css` |
| `OutputWriteError` | `write_output` |

`DesignToHTMLError` is the base class of all five. `convert_design` lets `FileNotFoundError` and `ValueError` from the loader through unchanged.
