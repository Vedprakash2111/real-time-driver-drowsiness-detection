"""Real-time driver drowsiness detection package."""


def main():
    """Start the webcam drowsiness detector."""
    from .detector import main as run_detector

    return run_detector()
