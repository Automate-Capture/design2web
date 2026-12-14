# Design2Web

Design2Web turns a PNG or JPG mockup of a web page into one HTML file with embedded CSS, by checking the image for a header, a sidebar and a footer and copying their colours.

It is an experimental implementation, run from a source checkout. It uses fixed brightness rules and no trained model. The repository has `pytest` tests; it records no accuracy measurement and no comparison against real design mockups.

![One 800 by 600 mockup goes through five stages to one index.html](assets/figures/pipeline-light.svg#only-light)
![One 800 by 600 mockup goes through five stages to one index.html](assets/figures/pipeline-dark.svg#only-dark)

*One 800 by 600 test mockup (navy header, dark sidebar, light content, grey footer) goes through five stages: load the image, find the bands by brightness, pick a dominant colour per region, and write one `index.html`.*

## What it does

- **Input.** One PNG or JPG file, 200 to 2000 pixels on each side.
- **Layout detection.** It looks at three fixed bands of the image (the top 15%, the left 25% and the bottom 15%). A band counts as a header, sidebar or footer when its average brightness differs from the whole image's by more than 15% of that average. The rest is the content area.
- **Colours.** For each detected region it reads three dominant colours with k-means. The first is the region's background; the text colour is white or black, chosen from the background's luminance.
- **Output.** One `output/index.html` with empty `div` elements (`header`, `sidebar`, `content`, `footer`) and Flexbox CSS in a `<style>` tag.

## What it does not do

It does not read text, images, buttons or any element inside a region, and it writes no JavaScript. The band sizes in the output are the fixed fractions, not measured edges. A sidebar whose brightness is close to the image average (light grey on a light page, for example) is not detected.

## Next

- [Installation](getting-started/installation.md): clone and install the three dependencies.
- [Quick Start](getting-started/quick-start.md): convert a test mockup.
- [Architecture](architecture.md) and [API Reference](reference.md).
- [Research](research.md): background and limits of the approach.
