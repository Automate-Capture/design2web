# Architecture

Design2Web is a short pipeline of plain functions. `main.convert_design(image_path)` calls them in order and returns the path of the written file.

```mermaid
graph LR
    A[main.convert_design] --> B[image_loader.load_image]
    B --> C[layout_detector.detect_layout_regions]
    C --> D[color_extractor.extract_colors]
    D --> E[html_generator.generate_html_structure and generate_css]
    E --> F[output_writer.write_output]
```

Every stage after loading wraps its failures in a subclass of `DesignToHTMLError` (defined in `types.py`), naming the stage.

## Modules

| Module | Role |
| :--- | :--- |
| `main.py` | `convert_design(image_path)`: runs the stages in order, inserts the CSS into a `<style>` tag in the HTML head, returns the absolute path of `./output/index.html`. |
| `image_loader.py` | `load_image(path)`: reads a PNG or JPG, checks each side is 200 to 2000 px, returns an `(H, W, 3)` `uint8` RGB array. |
| `layout_detector.py` | `detect_layout_regions(image)`: grayscale, then a brightness test on the top 15%, left 25% and bottom 15% bands (the middle 80% of each band is sampled; the band is kept when its mean differs from the image mean by more than 15% of that mean). Returns `header`, `sidebar`, `content`, `footer`, each `None` or `{x, y, width, height}`. |
| `color_extractor.py` | `extract_colors(image, regions)`: k-means with three clusters per detected region (`random_state=42`), with a random-sampling fallback. Returns region name to three RGB tuples. |
| `html_generator.py` | `generate_html_structure(regions)` writes empty `div` elements; `generate_css(regions, colors, image_width, image_height)` writes Flexbox CSS. Header and footer height are 15% of the viewport height and sidebar width is 25% of the viewport width, whatever the measured size. |
| `output_writer.py` | `write_output(html_content, output_dir="./output")`: checks the HTML parses, writes `index.html`, returns its absolute path. |
| `types.py` | `DesignToHTMLError` and one subclass per stage (`ImageLoadError`, `LayoutDetectionError`, `ColorExtractionError`, `HTMLGenerationError`, `OutputWriteError`). |

There are no `LayoutMap`, `ColorPalette` or `ImageObject` types: regions and colours are plain dictionaries and the image is a NumPy array.

## Where the stages are used by other repositories

The region dictionary is the format used by [design-genai](https://github.com/Automate-Capture/design-genai), [design-loop-ai](https://github.com/Automate-Capture/design-loop-ai) and [webgenai](https://github.com/Automate-Capture/webgenai); see the repository README for how each uses it.
