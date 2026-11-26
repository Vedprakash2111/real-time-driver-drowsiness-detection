# Testing

## Current Tests

`tests/test_aspect_ratios.py` covers:

- Open versus closed eye geometry
- Open versus closed mouth geometry
- Zero-width inputs for EAR and MAR

## Run Tests

```powershell
py -3.10 -m unittest discover -s tests -p "test_*.py"
```

## Syntax Compilation

```powershell
py -3.10 -m compileall -q main.py src tests
```

## Dependency Validation

```powershell
py -3.10 -m pip check
```

## Recommended Future Tests

- Dlib model existence and loadability
- Webcam availability
- Frame read success
- Largest-face selection
- State transitions for drowsiness and yawning
- Alert cooldown behavior
- Cleanup after an interrupted frame loop
- FPS benchmark under controlled hardware
