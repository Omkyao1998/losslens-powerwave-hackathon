"""Stage 2: fill missing days, flag long gaps, cap outliers."""

from losslens import config


def fill_missing(df, max_gap_days=7):
    raise NotImplementedError


def cap_outliers(df, z=3.0):
    raise NotImplementedError


def run():
    raise NotImplementedError
