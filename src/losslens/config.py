"""Central settings: paths, thresholds and model parameters."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
RAW, INTERIM, SYNTHETIC, OUTPUT = (DATA / p for p in ("raw", "interim", "synthetic", "output"))
MODELS = ROOT / "models"
DUCKDB_PATH = INTERIM / "losslens.duckdb"

SGCC_FILE = RAW / "sgcc_data.csv"

# Synthetic hierarchy
N_FEEDERS = 8
N_DTS = 40
TECHNICAL_LOSS_PCT = 0.06  # assumed technical loss on each DT

# Rules
DT_LOSS_FLAG_PCT = 0.10    # DT loss above 10% raises a rule flag
TOP_K_PCT = 0.05           # inspection list = top 5% of meters

# Model
RANDOM_STATE = 42
TEST_SIZE = 0.2
AVG_TARIFF_RS = 6.0        # assumption; replace with target DISCOM tariff
