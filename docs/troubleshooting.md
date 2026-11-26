# Troubleshooting

## `ModuleNotFoundError: No module named 'dlib'`

Install dependencies with Python 3.10:

```powershell
py -3.10 -m pip install -r .\requirements.txt
```

If dlib must compile, install Visual Studio C++ Build Tools and CMake.

## Dlib Build Fails

Use Python 3.10, not Python 3.11. Dlib 19.24.0 may fail on newer Python
versions because the Python C-API changed.

Also ensure CMake is available:

```powershell
py -3.10 -m pip install cmake==3.31.6
```

## OpenCV NumPy Import Error

Reinstall NumPy below major version 2:

```powershell
py -3.10 -m pip install --force-reinstall "numpy<2"
```

## `Could not open the webcam`

- Confirm that another application is not exclusively using the camera.
- Enable camera permissions for Python and desktop applications.
- Verify that `cv2.VideoCapture(0)` opens the correct device.
- Try closing Zoom, Teams, browser camera sessions, or camera utilities.

## Landmark Model Is Missing

Confirm these files exist:

- `assets/models/shape_predictor_68_face_landmarks.dat.bz2`
- `assets/models/shape_predictor_68_face_landmarks.dat`

The application extracts the compressed model automatically if it is absent.

## No Face Is Detected

- Improve lighting.
- Face the camera directly.
- Move closer to the camera.
- Remove significant facial or camera occlusion.
- Check whether the webcam preview is visible.
