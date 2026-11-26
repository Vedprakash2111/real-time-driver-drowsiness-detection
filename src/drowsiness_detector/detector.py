import bz2
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

import cv2
import dlib
from imutils import face_utils

from .aspect_ratios import eye_aspect_ratio, mouth_aspect_ratio


@dataclass(frozen=True)
class DetectorConfig:
    ear_threshold: float = 0.21
    mar_threshold: float = 0.75
    ear_consecutive_frames: int = 4
    mar_consecutive_frames: int = 4
    alert_cooldown_seconds: float = 2.0
    camera_index: int = 0


PROJECT_DIR = Path(__file__).resolve().parents[2]
MODEL_PATH = PROJECT_DIR / "assets" / "models" / "shape_predictor_68_face_landmarks.dat"
MODEL_ARCHIVE_PATH = Path(f"{MODEL_PATH}.bz2")


class DrowsinessState:
    def __init__(self, config: DetectorConfig) -> None:
        self.config = config
        self.closed_frames = 0
        self.yawn_frames = 0
        self.status = "Active"

    def update(self, ear: float, mar: float) -> str:
        self.closed_frames = (
            self.closed_frames + 1 if ear < self.config.ear_threshold else 0
        )
        self.yawn_frames = (
            self.yawn_frames + 1 if mar >= self.config.mar_threshold else 0
        )

        if self.closed_frames > self.config.ear_consecutive_frames:
            self.status = "DROWSY - WAKE UP"
        elif self.yawn_frames > self.config.mar_consecutive_frames:
            self.status = "YAWNING"
        else:
            self.status = "Active"
        return self.status

    def reset(self) -> None:
        self.closed_frames = 0
        self.yawn_frames = 0
        self.status = "Active"


def ensure_landmark_model() -> None:
    if MODEL_PATH.is_file():
        return

    if not MODEL_ARCHIVE_PATH.is_file():
        raise FileNotFoundError(
            "Missing facial landmark model. Download "
            "shape_predictor_68_face_landmarks.dat.bz2 and place it in "
            f"{PROJECT_DIR}"
        )

    print("[INFO] Extracting the bundled facial landmark model...")
    with bz2.open(MODEL_ARCHIVE_PATH, "rb") as source:
        with MODEL_PATH.open("wb") as destination:
            destination.writelines(source)


def beep_alert() -> None:
    try:
        if sys.platform.startswith("win"):
            import winsound

            winsound.Beep(2500, 1000)
    except (ImportError, RuntimeError, OSError):
        return


def draw_landmarks(frame, points, color) -> None:
    for x, y in points:
        cv2.circle(frame, (int(x), int(y)), 1, color, -1)


def draw_overlay(frame, ear: Optional[float], mar: Optional[float], fps: float,
                 status: str) -> None:
    status_color = (0, 0, 255) if status != "Active" else (0, 255, 0)
    cv2.putText(frame, f"Status: {status}", (10, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 0.75, status_color, 2)
    cv2.putText(frame, "Esc - Quit", (10, 20),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
    cv2.putText(frame, f"EAR: {ear:.2f}" if ear is not None else "EAR: --",
                (10, 78), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1)
    cv2.putText(frame, f"MAR: {mar:.2f}" if mar is not None else "MAR: --",
                (10, 98), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1)
    cv2.putText(frame, f"FPS: {fps:.1f}", (10, 118),
                cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1)


def run(config: Optional[DetectorConfig] = None) -> int:
    config = config or DetectorConfig()
    ensure_landmark_model()

    camera = cv2.VideoCapture(config.camera_index)
    if not camera.isOpened():
        print(f"[ERROR] Could not open webcam index {config.camera_index}.")
        return 1

    detector = dlib.get_frontal_face_detector()
    predictor = dlib.shape_predictor(str(MODEL_PATH))
    state = DrowsinessState(config)
    last_alert = 0.0
    previous_time = time.time()
    fps = 0.0

    try:
        while True:
            success, frame = camera.read()
            if not success:
                print("[ERROR] Failed to read a frame from the webcam.")
                return 1

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = detector(gray, 0)
            eye_color = (255, 255, 255)
            mouth_color = (255, 255, 255)
            ear = None
            mar = None

            if faces:
                face = max(faces, key=lambda rect: rect.width() * rect.height())
                x1, y1, x2, y2 = face.left(), face.top(), face.right(), face.bottom()
                cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 255, 255), 1)
                shape = face_utils.shape_to_np(predictor(gray, face))

                left_eye = shape[36:42]
                right_eye = shape[42:48]
                mouth = shape[60:68]
                ear = (eye_aspect_ratio(left_eye) + eye_aspect_ratio(right_eye)) / 2.0
                mar = mouth_aspect_ratio(mouth)
                status = state.update(ear, mar)

                if status == "DROWSY - WAKE UP":
                    eye_color = (0, 0, 255)
                    if time.monotonic() - last_alert >= config.alert_cooldown_seconds:
                        beep_alert()
                        last_alert = time.monotonic()
                elif status == "YAWNING":
                    mouth_color = (0, 0, 255)

                draw_landmarks(frame, mouth, mouth_color)
                draw_landmarks(frame, shape[36:48], eye_color)
            else:
                state.reset()

            draw_overlay(frame, ear, mar, fps, state.status)

            current_time = time.time()
            elapsed = current_time - previous_time
            if elapsed > 0:
                fps = 0.9 * fps + 0.1 * (1.0 / elapsed)
            previous_time = current_time

            cv2.imshow("Real-Time Driver Drowsiness Detection", frame)
            if cv2.waitKey(1) & 0xFF == 27:
                break
        return 0
    finally:
        camera.release()
        cv2.destroyAllWindows()


def main() -> int:
    try:
        return run()
    except FileNotFoundError as error:
        print(f"[ERROR] {error}")
        return 1
    except RuntimeError as error:
        print(f"[ERROR] {error}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
