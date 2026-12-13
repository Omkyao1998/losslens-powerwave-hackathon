"""Map SGCC customers to synthetic feeders and DTs and compute DT input energy (metered + technical loss + theft)."""

from losslens import config


def assign_meters_to_dts(meter_ids, n_dts=config.N_DTS, n_feeders=config.N_FEEDERS):
    raise NotImplementedError


def compute_dt_input_energy(daily_kwh, mapping, labels):
    raise NotImplementedError


def run():
    raise NotImplementedError
