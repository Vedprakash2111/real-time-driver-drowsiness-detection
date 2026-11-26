## Real-Time Driver Drowsiness Detection

This project detects prolonged eye closure and yawning using dlib facial landmarks,
Eye Aspect Ratio (EAR), Mouth Aspect Ratio (MAR), and consecutive-frame thresholds.

```text
AI-based-OpenCV-Projects/
|-- assets/models/       Facial landmark model
|-- docs/paper/          Published paper
|-- src/drowsiness_detector/
|   |-- detector.py      Camera loop and alert logic
|   `-- aspect_ratios.py EAR and MAR calculations
|-- tests/               Unit tests
|-- main.py              Application entry point
`-- requirements.txt
```

### Requirements

```powershell
py -3.10 -m pip install -r .\requirements.txt
```

The 68-point facial landmark model is stored in `assets/models/`. The compressed
archive is automatically extracted to the `.dat` file when needed.

### Run

```powershell
py -3.10 main.py
```

Press `Esc` to exit. The application displays EAR, MAR, FPS, and the active, yawning,
or drowsy state, and plays a Windows beep when drowsiness is detected.

### Screenshots

#### System Architecture

![System Architecture](docs/screenshot/Screenshot%202026-11-26%20164915.png)

#### Facial Landmark Detection

![Facial Landmark Detection](docs/screenshot/Screenshot%202026-11-26%20164843.png)

#### Real-Time Detection Output

![Real-Time Detection Output](docs/screenshot/Screenshot%202026-11-26%20164733.png)

#### Runtime: Active State

![Active State](docs/screenshot/Screenshot%202026-11-26%20175101.png)

#### Runtime: Drowsy State

![Drowsy State](docs/screenshot/Screenshot%202026-11-26%20175042.png)

#### Runtime: Repeated Drowsy Detection

![Repeated Drowsy Detection](docs/screenshot/Screenshot%202026-11-26%20175136.png)

### Documentation

- [Project Summary](docs/summary.md)
- [Architecture](docs/architecture.md)
- [Project Structure](docs/structure.md)
- [Project Files](docs/project_files.md)
- [Algorithms](docs/algorithms.md)
- [Setup](docs/setup.md)
- [Results](docs/results.md)
- [Testing](docs/testing.md)
- [Troubleshooting](docs/troubleshooting.md)
- [Research Paper](docs/paper/IJSRMES2026061.pdf)
