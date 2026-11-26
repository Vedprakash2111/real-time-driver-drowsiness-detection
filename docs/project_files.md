# Project Files and Responsibilities

This document explains which files are active in the application, which files
support development, and what role each file performs.

## Entry and Configuration

### `main.py`

The primary executable entry point.

```text
main.py
  -> imports src.drowsiness_detector.detector.main
  -> calls main() when this file is executed directly
```

It should remain thin: application behavior belongs in the package modules.

### `pyproject.toml`

Defines the installable Python package and project metadata:

- Package name and version
- Supported Python range
- Runtime dependencies
- Setuptools package discovery

The package discovered by setuptools is `src/drowsiness_detector`.

### `requirements.txt`

Defines dependencies for direct installation:

- `opencv-python==4.7.0.72`
- `imutils==0.5.4`
- `dlib==19.24.0`
- `numpy<2`

Use it when setting up the application from source.

### `.gitignore`

Excludes local/generated files:

- Python bytecode caches
- Virtual environments
- pytest caches
- Extracted dlib model file

The compressed dlib model remains trackable, while the extracted model is
ignored because it can be recreated locally.

### `README.md`

Provides the quick-start overview, repository layout summary, run command,
and links to detailed documentation.

## Source Package

### `src/drowsiness_detector/__init__.py`

Defines the public package namespace. Its `main()` helper lazily imports the
detector implementation so importing package utilities does not require
immediately loading dlib or OpenCV.

### `src/drowsiness_detector/detector.py`

The main runtime implementation. It:

1. Resolves model and archive paths.
2. Extracts the compressed dlib model when necessary.
3. Opens the default webcam.
4. Creates dlib's HOG face detector.
5. Loads the 68-point facial landmark predictor.
6. Reads frames and converts them to grayscale.
7. Selects the largest detected face.
8. Extracts left eye, right eye, and mouth landmarks.
9. Computes EAR and MAR.
10. Updates consecutive-frame counters.
11. Changes the visual and audio alert state.
12. Releases the camera and closes windows on exit.

This file owns the application's event loop and all webcam-facing behavior.

### `src/drowsiness_detector/aspect_ratios.py`

Contains pure geometric calculations and no camera or UI dependencies.

Functions:

- `euclidean_distance(a, b)` calculates the two-dimensional distance.
- `eye_aspect_ratio(eye)` calculates EAR for six eye landmarks.
- `mouth_aspect_ratio(mouth)` calculates MAR for eight inner-mouth landmarks.
- `isBlinked(...)` provides a compatibility helper for an individual eye's
  blink ratio.
- `isYawned(...)` provides a compatibility helper for mouth yawning.

The main detector uses `eye_aspect_ratio()` and `mouth_aspect_ratio()`.

## Assets

### `assets/models/shape_predictor_68_face_landmarks.dat.bz2`

The compressed official dlib 68-point facial landmark model distributed with
the project. It is the source artifact used by `ensure_landmark_model()`.

### `assets/models/shape_predictor_68_face_landmarks.dat`

The extracted runtime model. `detector.py` passes this path to dlib.

The `.dat` file is generated locally and is ignored by Git.

## Tests

### `tests/test_aspect_ratios.py`

Uses Python's `unittest` framework to verify:

- Open-eye EAR is greater than closed-eye EAR.
- Open-mouth MAR is greater than closed-mouth MAR.
- A zero-width landmark set returns `0.0` instead of dividing by zero.

It imports only the pure aspect-ratio module, so these tests do not open a
camera or require dlib.

## Documentation

### `docs/summary.md`

Provides a concise overview of the project purpose, implementation, workflow,
features, setup, results, and limitations.

### `docs/architecture.md`

Explains the runtime pipeline, components, and system boundaries.

### `docs/structure.md`

Summarizes top-level folders and their responsibilities.

### `docs/project_files.md`

Explains every important project file and how files call or depend on one another.

### `docs/algorithms.md`

Documents EAR, MAR, temporal filtering, thresholds, and alert policy.

### `docs/setup.md`

Provides installation, Python 3.10, C++ Build Tools, model, and run instructions.

### `docs/results.md`

Separates verified repository results from reported paper results and known
limitations.

### `docs/testing.md`

Documents test commands and recommended future test coverage.

### `docs/troubleshooting.md`

Lists setup and runtime failure diagnoses.

### `docs/paper/IJSRMES2026061.pdf`

The source research paper for the implementation.

### `docs/screenshot/`

Contains project visual documentation:

- `Screenshot 2026-11-26 164733.png` - real-time detection states
- `Screenshot 2026-11-26 164843.png` - 68-point facial landmarks
- `Screenshot 2026-11-26 164915.png` - system architecture diagram
- `Screenshot 2026-11-26 175042.png` - runtime drowsy state
- `Screenshot 2026-11-26 175101.png` - runtime active state
- `Screenshot 2026-11-26 175136.png` - repeated drowsy detection

## Runtime Call Flow

```text
User runs main.py
  -> main.py imports detector.main
  -> detector.main calls ensure_landmark_model
  -> detector opens the webcam
  -> detector loads dlib and the 68-point model
  -> every frame uses aspect_ratios calculations
  -> temporal counters determine Active, YAWNING, or DROWSY
  -> detector draws status and optionally plays a beep
  -> Esc closes the camera and windows
```

## Generated Files

The following are generated and should not be edited manually:

- `assets/models/shape_predictor_68_face_landmarks.dat`
- `__pycache__/` directories
- `*.pyc` files
