# bg-removal-application

Remove the background from an image, in the browser or from the command line.

## Web app

`index.html` runs entirely in the browser; images are not uploaded to a server.
It needs an internet connection to download the library and model.

To run it locally (opening the file directly may not work):

```bash
python -m http.server 8000
```

Then open http://localhost:8000.

## Python script

Requires Python 3.12 or newer (needed by the current rembg) and pip.

```bash
pip install -r requirements.txt
python bg-removal.py photo.jpg                  # writes photo-no-bg.png
python bg-removal.py photo.jpg -o result.png
```

The first run downloads the model, so it takes longer. Pick another rembg model
with `-m`, and check that model's license before commercial use.
