from pathlib import Path

PROJ_ROOT = Path(__file__).parent.parent.parent
DATA_DIR = PROJ_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

DATASET_SETS = ("set-a", "set-b", "set-c")
DATASET_DIRS = {name: RAW_DATA_DIR / name for name in DATASET_SETS}
DATASET_NAME = "all"

# Retained for workflows that explicitly select one set.
TEST_SET = "set-c"
TEST_SET_DIR = RAW_DATA_DIR / TEST_SET

PAPER_DIR = PROJ_ROOT / "paper"
