"""Download Kaggle datasets into each task's data/ folder, using keys from .env.

Usage (from the repo root, venv active):
    python download_data.py B1          # one task
    python download_data.py B1 B2 B3    # several
"""
import os
import sys
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / ".env")  # must run before importing kaggle: it authenticates on import

if not (os.getenv("KAGGLE_USERNAME") and os.getenv("KAGGLE_KEY")):
    sys.exit("Fill KAGGLE_USERNAME and KAGGLE_KEY in .env first (see .env.example).")

from kaggle.api.kaggle_api_extended import KaggleApi  # noqa: E402

DATASETS = {
    "B1": ("shivamb/real-or-fake-fake-jobposting-prediction", "B1_Fake_Job_Postings"),
    "B2": ("zynicide/wine-reviews", "B2_Wine_Reviews"),
    "B3": ("nicapotato/womens-ecommerce-clothing-reviews", "B3_Clothing_Reviews"),
}

api = KaggleApi()
api.authenticate()
for task in sys.argv[1:] or ["B1"]:
    slug, folder = DATASETS[task.upper()]
    dest = ROOT / folder / "data"
    dest.mkdir(parents=True, exist_ok=True)
    print(f"{task}: downloading {slug} -> {dest}")
    api.dataset_download_files(slug, path=str(dest), unzip=True)
print("done")
