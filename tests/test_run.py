import sys
import types
from unittest.mock import MagicMock

sys.modules.setdefault("flywheel_gear_toolkit", types.SimpleNamespace(GearToolkitContext=object))

import run


def test_main_keeps_other_measurements(monkeypatch, caplog):
    caplog.set_level("INFO")
    monkeypatch.setattr(run, "parse_config", lambda ctx: ("/x/seg_manual.nii.gz", None, {"segmentation_type": 0}))
    monkeypatch.setattr(run, "run", lambda path: ({"vol": 2}, {"area": 3}))
    session = MagicMock(id="5f0c", label="SUBJ-1 2020-01-01")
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
    assert "5f0c" in caplog.text
    assert "SUBJ-1" not in caplog.text
