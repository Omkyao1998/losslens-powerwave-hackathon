"""Stage 6: score every meter and estimate lost kWh."""

from losslens import config


def score_meters(model, features):
    raise NotImplementedError


def estimate_lost_kwh(daily_kwh, mapping):
    raise NotImplementedError


def run():
    raise NotImplementedError
