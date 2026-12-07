"""Display-only head blur for data-exploration figures (settings: configs/input_contract.yaml).

MEVA frames shown in a notebook have the top part of every annotated person box destroyed:
pixelated to a few blocks, then blurred. This over-blurs on purpose; it needs no pose model.
"""

from __future__ import annotations

import numpy as np


def blur_top(
    img: np.ndarray,
    box: list[float],
    top_fraction: float,
    pixelate_blocks: int,
    gaussian_sigma: float,
) -> None:
    """Blur, in place, the top `top_fraction` of `box` [x1, y1, x2, y2] in `img`."""
    import cv2

    h, w = img.shape[:2]
    x1, y1, x2, y2 = (int(round(v)) for v in box)
    x1, y1, x2 = max(0, x1), max(0, y1), min(w, x2)
    y2 = min(h, y1 + max(2, round(top_fraction * (y2 - y1))))
    roi = img[y1:y2, x1:x2]
    if roi.shape[0] < 2 or roi.shape[1] < 2:
        return
    n = pixelate_blocks
    small = cv2.resize(roi, (n, n), interpolation=cv2.INTER_AREA)
    big = cv2.resize(small, (roi.shape[1], roi.shape[0]), interpolation=cv2.INTER_LINEAR)
    roi[:] = cv2.GaussianBlur(big, (0, 0), gaussian_sigma)
