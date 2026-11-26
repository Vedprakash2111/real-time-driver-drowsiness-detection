# Project Structure

```text
AI-based-OpenCV-Projects/
|-- assets/
|   `-- models/
|       |-- shape_predictor_68_face_landmarks.dat
|       `-- shape_predictor_68_face_landmarks.dat.bz2
|-- docs/
|   |-- summary.md
|   |-- architecture.md
|   |-- structure.md
|   |-- project_files.md
|   |-- algorithms.md
|   |-- setup.md
|   |-- results.md
|   |-- testing.md
|   |-- troubleshooting.md
|   |-- screenshot/
|   |   |-- Screenshot 2026-11-26 164733.png
|   |   |-- Screenshot 2026-11-26 164843.png
|   |   |-- Screenshot 2026-11-26 164915.png
|   |   |-- Screenshot 2026-11-26 175042.png
|   |   |-- Screenshot 2026-11-26 175101.png
|   |   `-- Screenshot 2026-11-26 175136.png
|   `-- paper/
|       `-- IJSRMES2026061.pdf
|-- src/
|   `-- drowsiness_detector/
|       |-- __init__.py
|       |-- detector.py
|       `-- aspect_ratios.py
|-- tests/
|   `-- test_aspect_ratios.py
|-- main.py
|-- pyproject.toml
|-- requirements.txt
|-- README.md
`-- .gitignore
```

## Folder Responsibilities

### `src/drowsiness_detector`

Contains production package code. No model training or dataset artifacts are
stored in this folder.

### `assets/models`

Contains the pre-trained dlib 68-point facial landmark model. The `.bz2` archive
is the portable source artifact; the extracted `.dat` file is ignored by Git.

### `tests`

Contains focused tests for aspect-ratio calculations and zero-width geometry.

### `docs`

Contains implementation documentation and the project research paper.

### `main.py`

The minimal executable entry point for users.
