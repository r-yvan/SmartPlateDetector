# Car Number Plate Extraction System

Professional-grade car number plate extraction system using a 6-step pipeline.

## Pipeline Architecture

1. **Detection**: Detect number plates using OpenCV Haar Cascades/YOLO.
2. **Alignment**: Perspective correction and grayscale/threshold preprocessing.
3. **OCR**: Character extraction with Tesseract.
4. **Validation**: Regex-based format validation (defaulting to Rwandan national format).
5. **Temporal**: Filtering across multiple frames to reduce noise and ensure consistency.
6. **Save**: Log confirmed plates with timestamps to `data/plates.csv`.

## Repository Structure

- `src/`: Core pipeline modules (`camera.py`, `detect.py`, `align.py`, `ocr.py`, `validate.py`, `temporal.py`).
- `data/`: Directory for saved plate logs.
- `screenshots/`: Captured results and validation screenshots.
- `main.py`: Entry point for the full pipeline.
- `requirements.txt`: Python dependencies.

## Installation

```bash
pip install -r requirements.txt
```

_Note: Make sure `tesseract` OCR engine is installed on your system._

## Usage

Run the main script to start the live pipeline from your camera:

```bash
python main.py
```

## Results

Detected and confirmed plates are saved in `data/plates.csv`.
