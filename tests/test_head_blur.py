import numpy as np
import pytest

cv2 = pytest.importorskip("cv2")

from behavior.actions.head_blur import blur_top  # noqa: E402


def test_blur_top_changes_only_the_top_of_the_box():
    rng = np.random.default_rng(0)
    img = rng.integers(0, 255, (100, 80, 3), dtype=np.uint8)
    before = img.copy()
    blur_top(img, [10, 20, 50, 80], top_fraction=0.3, pixelate_blocks=4, gaussian_sigma=6)
    assert not np.array_equal(img[20:38, 10:50], before[20:38, 10:50])  # top 30% of the box blurred
    outside = np.ones(img.shape[:2], bool)
    outside[20:38, 10:50] = False
    assert np.array_equal(img[outside], before[outside])
    assert img[20:38, 10:50].std() < before[20:38, 10:50].std() / 3  # detail destroyed


def test_blur_top_ignores_boxes_outside_the_image():
    img = np.zeros((10, 10, 3), np.uint8)
    blur_top(img, [50, 50, 60, 60], 0.3, 4, 6)
    assert not img.any()
