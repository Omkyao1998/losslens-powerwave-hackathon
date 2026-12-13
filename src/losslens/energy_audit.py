"""Stage 3: DT-level loss % (input minus billed) and rule-based flags."""

from losslens import config


def dt_loss_pct(dt_input, billed):
    raise NotImplementedError


def rule_flags(audit, threshold=config.DT_LOSS_FLAG_PCT):
    raise NotImplementedError


def run():
    raise NotImplementedError
