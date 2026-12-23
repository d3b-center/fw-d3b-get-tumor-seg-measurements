import nibabel as nib
import numpy as np
import pytest

from fw_gear_functions.main import run


def save_seg(folder, data):
    path = folder / "seg.nii.gz"
    nib.save(nib.Nifti1Image(data, np.diag([1.5, 1.5, 3, 1])), path)  # 6.75 mm³ per voxel
    return path


def test_run_measures_volumes_in_mm3_and_axes_on_the_largest_slice(tmp_path):
    data = np.zeros((20, 20, 5), np.int16)
    data[4:14, 4:12, 2] = 1  # 80 voxels
    data[0:2, 0:2, 3] = 2

    three_d, two_d = run(save_seg(tmp_path, data))

    assert three_d["enhancing"] == pytest.approx(80 * 6.75)
    assert three_d["nonenhancing"] == pytest.approx(4 * 6.75)
    assert three_d["whole_tumor"] == pytest.approx(84 * 6.75)
    assert two_d["largest_slice_index"] == 2
    assert two_d["major_axis"] >= two_d["minor_axis"] > 0
    assert two_d["cross_sectional_area"] > 0


def test_run_keeps_the_volume_of_a_one_voxel_tumor(tmp_path):
    data = np.zeros((10, 10, 3), np.int16)
    data[5, 5, 1] = 1

    three_d, two_d = run(save_seg(tmp_path, data))

    assert three_d["whole_tumor"] == pytest.approx(6.75)
    assert set(two_d.values()) == {None}


def test_run_without_tumor_logs_why_there_are_no_2d_values(tmp_path, caplog):
    three_d, two_d = run(save_seg(tmp_path, np.zeros((10, 10, 3), np.int16)))

    assert set(three_d.values()) == {0}
    assert set(two_d.values()) == {None}
    assert "no tumor voxel in the segmentation" in caplog.text
    assert "seg.nii.gz" not in caplog.text


def test_run_measures_a_mask_whose_labels_are_not_exact_integers(tmp_path):
    data = np.zeros((20, 20, 5), np.int16)
    data[4:14, 4:12, 2] = 1
    path = save_seg(tmp_path, data)
    img = nib.load(path)
    resaved = tmp_path / "resaved.nii.gz"
    nib.save(nib.Nifti1Image(img.get_fdata(), img.affine, img.header), resaved)  # 1 is read back as 1.00000006

    assert run(resaved) == run(path)
