# Computer Vision Starter

A beginner-friendly computer vision project using Python and OpenCV. It can:
- Load an image
- Convert it to grayscale
- Detect edges with Canny
- Save the processed result

## Setup

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS / Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

## Run

Put an image in the project folder (for example `input.jpg`), then:

```bash
python main.py input.jpg
```

The result is saved as `output_edges.jpg`.

## Project structure

```text
computer-vision-starter/
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Next ideas

Try changing the Canny thresholds, adding face detection, or extending this project to webcam object detection.
