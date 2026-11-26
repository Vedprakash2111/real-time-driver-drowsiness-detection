# Setup Guide

## Prerequisites

- Windows 10 or Windows 11
- Python 3.10
- A working webcam
- Internet access for initial package/model setup
- Visual Studio 2022 C++ Build Tools for source builds of dlib

## Installation

From the repository root:

```powershell
py -3.10 -m pip install --upgrade pip setuptools wheel
py -3.10 -m pip install -r .\requirements.txt
```

Install Visual Studio C++ Build Tools if pip reports that dlib cannot compile:

```powershell
winget install --id Microsoft.VisualStudio.2022.BuildTools --exact --override "--wait --passive --add Microsoft.VisualStudio.Workload.VCTools --includeRecommended"
```

## Landmark Model

The model is stored in `assets/models/`.

- Compressed source: `shape_predictor_68_face_landmarks.dat.bz2`
- Extracted runtime model: `shape_predictor_68_face_landmarks.dat`

The application extracts the archive automatically if the `.dat` file is absent.
The extracted `.dat` file is intentionally ignored by Git.

## Run

```powershell
py -3.10 .\main.py
```

Press `Esc` to close the application.

## Package Check

```powershell
py -3.10 -m pip check
py -3.10 -m unittest discover -s tests -p "test_*.py"
```
