# Installation

The repository is not on PyPI and has no installable package: its modules sit at the top level of the checkout. Clone it and install the dependencies (NumPy, Pillow, scikit-learn, plus `pytest`):

```bash
git clone https://github.com/Automate-Capture/design2web.git
pip install -r design2web/requirements.txt
```

Python 3.10 or later.

`pip install design2web` and `pip install -e .` do not work: there is no published package, and the build configuration in `pyproject.toml` does not name a package directory, so an editable install fails.

## Import path

The repository's `types.py` has the same name as the standard library's `types` module. Python breaks if the checkout is the first place it looks for imports (the current directory, or `sys.path.insert(0, ...)`). Add the checkout to the **end** of `sys.path` and run your script from a different directory:

```python
import sys
sys.path.append("/path/to/design2web")
```

## Running the tests

```bash
cd design2web
pytest
```
