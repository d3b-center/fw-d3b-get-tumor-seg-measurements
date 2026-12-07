import sys
import types
from unittest.mock import MagicMock

sys.modules.setdefault("flywheel_gear_toolkit", types.SimpleNamespace(GearToolkitContext=object))
sys.modules.setdefault("fw_core_client", types.SimpleNamespace(CoreClient=object))
sys.modules.setdefault("flywheel", types.SimpleNamespace(GearContext=MagicMock()))

import run


def test_main_keeps_other_measurements(monkeypatch):
    monkeypatch.setattr(run, "parse_config", lambda ctx: (None, "/x/seg_manual.nii.gz", None, {"segmentation_type": 0}))
    monkeypatch.setattr(run, "run", lambda path: ({"vol": 2}, {"area": 3}))
    session = MagicMock()
    session.reload.return_value = session
    session.info = {
        "measurements": {
            "other": {"a": 1},
            "tumor_segm": {
                "manual": {"3d": "old", "2d": "old"},
                "model_predicted": {"3d": {"v": 9}, "2d": {"a": 9}},
            },
        }
    }
    ctx = MagicMock()
    ctx.client.get.return_value = session

    run.main(ctx)

    m = session.update_info.call_args[0][0]["measurements"]
    assert m["other"] == {"a": 1}
    assert m["tumor_segm"]["model_predicted"] == {"3d": {"v": 9}, "2d": {"a": 9}}
    assert m["tumor_segm"]["manual"] == {"3d": {"vol": 2}, "2d": {"area": 3}}
