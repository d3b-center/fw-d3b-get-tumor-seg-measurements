import math

import cv2
import numpy as np
import pytest

from fw_gear_functions.image_proc import (
    calculate_cross_section_area_ellipse,
    find_major_minor_axes,
)


def test_area_from_full_axis_lengths():
    assert calculate_cross_section_area_ellipse(10, 6) == pytest.approx(math.pi * 15)


def test_area_of_circle_slice():
    mask = np.zeros((100, 100), np.uint8)
    cv2.circle(mask, (50, 50), 20, 1, -1)
    (_, (d1, d2), _) = find_major_minor_axes(mask)
    area = calculate_cross_section_area_ellipse(d1, d2)
    assert area == pytest.approx(mask.sum(), rel=0.1)
