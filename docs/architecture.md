# System Architecture

## Overview

The system is a real-time, sequential computer-vision pipeline:

```text
Webcam
  -> OpenCV frame acquisition
  -> Grayscale conversion
  -> dlib HOG face detection
  -> 68-point facial landmark localization
  -> EAR and MAR calculation
  -> Consecutive-frame state filtering
  -> Visual status and Windows audio alert
```

## Components

### Application Entry Point

`main.py` imports and starts `src/drowsiness_detector/detector.py`.

### Frame Acquisition

`cv2.VideoCapture(0)` opens the default webcam. Frames are converted to grayscale
before face detection.

### Face Detection

dlib's HOG-based frontal face detector returns candidate face rectangles. When
multiple faces are detected, the application selects the largest rectangle.

### Landmark Detection

dlib's 68-point predictor locates the eyes and mouth. The application uses:

- Eye landmarks: 36-47
- Mouth landmarks: 60-67

### Feature Extraction

`src/drowsiness_detector/aspect_ratios.py` calculates:

- Eye Aspect Ratio (EAR)
- Mouth Aspect Ratio (MAR)

### State Decision

The detector tracks consecutive frames:

- EAR below `0.21` for more than 4 frames: drowsy state
- MAR at or above `0.75` for more than 4 frames: yawning state
- No sustained trigger or no detected face: active state

### Output

The system draws facial landmarks, face state, EAR, MAR, and FPS on the frame.
Repeated drowsiness alerts are rate-limited to every two seconds.

## Runtime Resource Boundaries

- The application requires a webcam.
- Windows is required for the `winsound.Beep` implementation.
- The landmark model is loaded into process memory.
- No network service or GPU is required.
