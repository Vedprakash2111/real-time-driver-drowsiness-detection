import unittest

from src.drowsiness_detector.aspect_ratios import eye_aspect_ratio, mouth_aspect_ratio
from src.drowsiness_detector.detector import DetectorConfig, DrowsinessState


class AspectRatioTests(unittest.TestCase):
    def test_open_eye_has_higher_ratio_than_closed_eye(self):
        open_eye = [
            (0, 10),
            (2, 12),
            (4, 12),
            (8, 10),
            (6, 12),
            (4, 8),
        ]
        closed_eye = [
            (0, 10),
            (2, 10),
            (4, 10),
            (8, 10),
            (6, 10),
            (4, 10),
        ]

        self.assertGreater(eye_aspect_ratio(open_eye), eye_aspect_ratio(closed_eye))

    def test_open_mouth_has_higher_ratio_than_closed_mouth(self):
        closed_mouth = [
            (0, 10), (2, 10), (4, 10), (6, 10), (8, 10),
            (6, 10), (4, 10), (2, 10),
        ]
        open_mouth = [
            (0, 10), (2, 18), (4, 20), (6, 18), (8, 10),
            (6, 2), (4, 0), (2, 2),
        ]

        self.assertGreater(mouth_aspect_ratio(open_mouth), mouth_aspect_ratio(closed_mouth))

    def test_zero_width_returns_zero(self):
        eye = [(5, 5), (5, 6), (5, 6), (5, 5), (5, 6), (5, 6)]
        mouth = [(5, 5), (5, 6), (5, 7), (5, 8), (5, 5), (5, 4), (5, 3), (5, 2)]

        self.assertEqual(eye_aspect_ratio(eye), 0.0)
        self.assertEqual(mouth_aspect_ratio(mouth), 0.0)


class DrowsinessStateTests(unittest.TestCase):
    def test_drowsy_requires_more_than_configured_frames(self):
        state = DrowsinessState(DetectorConfig())

        for _ in range(4):
            self.assertEqual(state.update(0.15, 0.30), "Active")

        self.assertEqual(state.update(0.15, 0.30), "DROWSY - WAKE UP")

    def test_yawn_requires_more_than_configured_frames(self):
        state = DrowsinessState(DetectorConfig())

        for _ in range(4):
            self.assertEqual(state.update(0.30, 0.90), "Active")

        self.assertEqual(state.update(0.30, 0.90), "YAWNING")

    def test_reset_clears_all_counters_and_status(self):
        state = DrowsinessState(DetectorConfig())
        state.update(0.15, 0.90)
        state.reset()

        self.assertEqual(state.closed_frames, 0)
        self.assertEqual(state.yawn_frames, 0)
        self.assertEqual(state.status, "Active")


if __name__ == "__main__":
    unittest.main()
