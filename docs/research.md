# Research Background: Design2Web

## 1. Introduction and Problem Statement

The modern digital landscape is heavily reliant on the rapid prototyping and deployment of web interfaces. Designers frequently create high-fidelity mockups using image-based tools (e.g., Figma exports, Photoshop renderings) to communicate visual concepts before handing them off to front-end developers. This process often involves a significant, time-consuming manual translation phase—recreating the visual structure, layout, and styling of a static raster image (PNG/JPG) into semantic, functional, and responsive HTML and CSS code.

The core research problem addressed by Design2Web is the **automation of the static-to-dynamic design translation pipeline**. Specifically, this repository implements a proof-of-concept tool capable of ingesting a single, flattened design mockup image and automatically generating a minimal, runnable HTML/CSS structure that approximates the visual layout of the input.

While the goal is to automate this conversion, the underlying technical challenge is one of **visual inference**: how can a computer program reliably decompose a continuous, pixel-based representation of a user interface into discrete, semantically meaningful structural components (e.g., header, main content area, navigation sidebar)?

## 2. Related Work and Existing Approaches

The field of automated UI generation sits at the intersection of Computer Vision, Machine Learning, and Software Engineering. Existing approaches can be broadly categorized as follows:

### 2.1. Structured Design Tool APIs 
The most robust solutions leverage the native data structures provided by design tools. Platforms like Figma and Sketch offer APIs that allow developers to access the underlying component hierarchy, constraints, and styling information directly. This approach bypasses the need for image interpretation entirely, giving exact structure and styling for files that are available.

### 2.2. Machine Learning Vision Models
More advanced research utilizes deep learning models, particularly Vision Transformers (ViTs) and multimodal models (e.g., GPT-4V). These models are trained on large datasets of paired (Design Mockup $\leftrightarrow$ Code) examples. They are used for inferring intent and generating richer code than fixed rules can. These methods are outside this repository, which contains none of them.

### 2.3. Heuristic Image Processing (This Repository)
This implementation does not use a trained model. It applies fixed rules to the pixel array:
*   **Brightness bands:** the image is converted to grayscale, and the top 15%, left 25% and bottom 15% are each compared with the whole-image mean. A band whose mean differs by more than 15% of the image mean is reported as a header, sidebar or footer.
*   **Colour clustering:** k-means (three clusters) on the pixels of each detected region gives its dominant colours.

It uses no edge detection and no spatial clustering, and the band sizes are fixed fractions of the image, not measured edges.

**Limits.** Anything inside a region (text, images, buttons) is ignored. A sidebar or header whose brightness is near the image average is missed, and a region that is not at the top, left or bottom is never found. Shadows, gradients and overlapping elements change the band means and can flip a decision. The repository records no accuracy figure and no comparison with the approaches above.

## 3. What the Repository Contributes

Design2Web is a small, self-contained reference for the image-to-HTML step: about 1,300 lines of Python (docstrings included) with NumPy, Pillow and scikit-learn, no network access and no GPU. Its region dictionary (`header`, `sidebar`, `content`, `footer`, each `None` or `{x, y, width, height}`) is the format that the related repositories design-genai, design-loop-ai and webgenai use.

It is not a measured baseline: no benchmark of mockups with known layouts was run, so nothing here says how often the detected layout matches the design.

## 4. References

[1] LeCun, Y., Bengio, Y., & Hinton, G. (2015). Deep learning. *Nature*, *521*(7553), 436–444. (Relevant to the power of modern ML vision models.)

[2] Figma Documentation. (n.d.). *Figma API Reference*. Retrieved from Figma Developer Portal. (Reference for structured design data access.)

[3] Goodfellow, I., Bengio, Y., & Courville, A. (2016). *Deep Learning*. MIT Press. (Foundational text on neural network architectures.)
