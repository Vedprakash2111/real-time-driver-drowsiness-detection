# Project Summary

## Overview

This project implements real-time driver drowsiness detection using OpenCV,
dlib, and 68-point facial landmark localization. It monitors eye closure and
mouth opening through the Eye Aspect Ratio (EAR) and Mouth Aspect Ratio (MAR),
then uses consecutive-frame filtering to reduce false alerts.

## Objective

The objective is to provide a lightweight, non-intrusive fatigue warning system
that can identify prolonged eye closure and yawning without specialized sensors
or GPU hardware.

## Processing Pipeline

```text
Webcam
  -> Frame acquisition
  -> Grayscale conversion
  -> dlib face detection
  -> 68-point landmark detection
  -> EAR and MAR calculation
  -> Consecutive-frame filtering
  -> Active, yawning, or drowsy status
  -> Visual and audio warning
```

## Main Features

- Real-time webcam monitoring
- HOG-based dlib face detection
- 68-point facial landmark localization
- Eye closure detection using EAR
- Yawning detection using MAR
- Consecutive-frame temporal filtering
- FPS, EAR, MAR, and state display
- Windows audio warning for drowsiness
- Automatic extraction of the compressed landmark model
- Safe cleanup of camera and OpenCV resources

## Detection Thresholds

| Indicator | Threshold | Trigger |
|---|---:|---|
| EAR | Below 0.21 | Drowsiness counter |
| MAR | 0.75 or above | Yawning counter |
| Consecutive frames | More than 4 | Drowsy or yawning state |

## Technology

- Python 3.10
- OpenCV 4.7.0
- dlib 19.24.0
- imutils 0.5.4
- NumPy below version 2

## Project Structure

```text
main.py
src/drowsiness_detector/detector.py
src/drowsiness_detector/aspect_ratios.py
assets/models/
tests/
docs/
```

## Run

```powershell
py -3.10 -m pip install -r .\requirements.txt
py -3.10 main.py
```

Press `Esc` to stop the application.

## Verification

- 6 focused unit tests cover EAR, MAR, state transitions, and reset behavior.
- Python source compilation passes.
- dlib and the 68-point model load successfully.
- OpenCV loads successfully.
- The default webcam opens successfully.
- Package dependencies pass `pip check`.

## Reported Results

The accompanying research paper reports approximately 93-95% accuracy and
26-30 FPS on standard CPU hardware. These values describe the paper evaluation;
the repository test suite does not replace a labeled dataset-based benchmark.

## Limitations

- Fixed thresholds may vary across users.
- Low-light conditions can affect face and landmark detection.
- Glasses or partial face occlusion can reduce accuracy.
- Significant head rotation can hide landmarks.
- Webcams and environmental lighting affect real-world performance.

## Further Information

- [Architecture](architecture.md)
- [Project Structure](structure.md)
- [Project Files](project_files.md)
- [Algorithms](algorithms.md)
- [Setup](setup.md)
- [Results](results.md)
- [Testing](testing.md)
- [Troubleshooting](troubleshooting.md)
