"""Basic checks. Run with: pytest"""
import pytest

from losslens import config


def test_thresholds_are_sane():
    assert 0 < config.DT_LOSS_FLAG_PCT < 1
    assert 0 < config.TOP_K_PCT < 1


@pytest.mark.skipif(not (config.OUTPUT / "meter_risk_scores.parquet").exists(), reason="pipeline not run yet")
def test_risk_scores_have_reasons():
    import pandas as pd

    df = pd.read_parquet(config.OUTPUT / "meter_risk_scores.parquet")
    assert {"meter_id", "theft_score", "reason_1"} <= set(df.columns)
    assert df["theft_score"].between(0, 1).all()
