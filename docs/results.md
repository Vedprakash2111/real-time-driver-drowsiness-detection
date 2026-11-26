# Results and Evaluation

## Implementation Status

The repository currently provides a working real-time EAR/MAR prototype. The
following runtime properties have been verified:

- dlib 19.24.0 loads successfully.
- OpenCV 4.7.0 loads successfully.
- The 68-point landmark model loads successfully.
- The default webcam opens successfully.
- EAR/MAR unit tests pass.

## Reported Research Results

The accompanying paper reports:

- Accuracy: approximately 93-95%
- Processing: approximately 26-30 FPS
- Evaluation: varying lighting conditions
- Indicators: EAR and MAR with consecutive-frame filtering

These values are reported research results and are not an automatically
generated result from the current repository test suite. A repeatable labeled
dataset and evaluation script are required to reproduce them independently.

## Known Runtime Limitations

- Fixed thresholds may not suit every face or eye shape.
- Low light and strong backlighting can reduce landmark accuracy.
- Glasses and facial occlusion may affect landmark tracking.
- Extreme head rotation can reduce face or landmark visibility.
- Drowsiness state depends on face detection staying stable across frames.
- Environmental and user-specific calibration can improve false-positive rates.

## Verification Scope

The current tests verify EAR/MAR geometry, including zero-width inputs. They do
not validate a full confusion matrix or FPS because labeled video data and an
automated webcam benchmark are not included in the repository.
