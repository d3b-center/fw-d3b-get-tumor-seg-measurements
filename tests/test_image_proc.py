import math

import cv2
import numpy as np
import pytest

from fw_gear_functions.image_proc import (
    calculate_3d_volumes,
    calculate_cross_section_area_ellipse,
    find_largest_tumor_slice,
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


def test_slice_and_volume_count_the_same_voxels():
    mask = np.zeros((8, 8, 3))
    mask[2:6, 2:6, 1] = 5  # a label above 4 is tumor
    mask[0, 0, 0] = np.nan  # not a number is not tumor
    index, tumor = find_largest_tumor_slice(mask)
    assert (index, tumor.sum()) == (1, 16)
    assert calculate_3d_volumes(mask, 1.0, {0: "background"}) == {"whole_tumor": 16}


def test_axes_of_a_rectangle():
    mask = np.zeros((40, 40), np.uint8)
    mask[5:25, 5:35] = 1  # its outline is only 4 points with CHAIN_APPROX_SIMPLE
    _, axes, _ = find_major_minor_axes(mask)
    assert (max(axes), min(axes)) == pytest.approx((35, 21), abs=1)


@pytest.mark.parametrize(
    "shape",
    [
        [[1] * 10],  # one voxel wide: fitEllipse returns axes of 0
        [[1] * 40] * 4,  # fitEllipse returns a major axis of 72 for a length of 40
        [[1, 0], [1, 1], [1, 1]],  # fitEllipse returns a major axis of over 10000
    ],
)
def test_no_axes_when_the_ellipse_is_not_plausible(shape):
    with pytest.raises(ValueError, match="no plausible ellipse"):
        find_major_minor_axes(np.pad(np.array(shape, np.uint8), 3))
