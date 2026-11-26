import math


def euclidean_distance(point_a, point_b):
    return math.hypot(point_a[0] - point_b[0], point_a[1] - point_b[1])


def eye_aspect_ratio(eye):
    vertical1 = euclidean_distance(eye[1], eye[5])
    vertical2 = euclidean_distance(eye[2], eye[4])
    horizontal = euclidean_distance(eye[0], eye[3])
    if horizontal == 0:
        return 0.0
    return (vertical1 + vertical2) / (2.0 * horizontal)


def mouth_aspect_ratio(mouth):
    vertical1 = euclidean_distance(mouth[1], mouth[7])
    vertical2 = euclidean_distance(mouth[2], mouth[6])
    vertical3 = euclidean_distance(mouth[3], mouth[5])
    horizontal = euclidean_distance(mouth[0], mouth[4])
    if horizontal == 0:
        return 0.0
    return (vertical1 + vertical2 + vertical3) / (2.0 * horizontal)


def is_blinked(point_a, point_b, point_c, point_d, point_e, point_f):
    horizontal = euclidean_distance(point_a, point_f)
    if horizontal == 0:
        return False
    ratio = (
        euclidean_distance(point_b, point_d)
        + euclidean_distance(point_c, point_e)
    ) / (2.0 * horizontal)
    return ratio < 0.21


def is_yawned(point_a, point_b, point_c, point_d, point_e, point_f, point_g, point_h):
    mouth = [
        point_a,
        point_b,
        point_c,
        point_d,
        point_e,
        point_f,
        point_g,
        point_h,
    ]
    return mouth_aspect_ratio(mouth) >= 0.75


# Backward-compatible names retained for existing integrations.
isBlinked = is_blinked
isYawned = is_yawned
