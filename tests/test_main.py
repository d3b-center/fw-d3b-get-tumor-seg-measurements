import nibabel as nib
import numpy as np
import pytest

from fw_gear_functions.main import run


def test_run_measures_volumes_in_mm3(tmp_path):
    data = np.zeros((20, 20, 5), np.int16)
    data[4:14, 4:12, 2] = 1  # 80 voxels
    data[0:2, 0:2, 3] = 2
    path = tmp_path / "seg.nii.gz"
    nib.save(nib.Nifti1Image(data, np.diag([1.5, 1.5, 3, 1])), path)  # 6.75 mm³ per voxel

    three_d, _ = run(path)

    assert three_d["enhancing"] == pytest.approx(80 * 6.75)
    assert three_d["nonenhancing"] == pytest.approx(4 * 6.75)
    assert three_d["whole_tumor"] == pytest.approx(84 * 6.75)
