from pathlib import Path

PROJ_ROOT = Path(__file__).parent.parent.parent
DATA_DIR = PROJ_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

TEST_SET = "set-c"
TEST_SET_DIR = RAW_DATA_DIR / TEST_SET
