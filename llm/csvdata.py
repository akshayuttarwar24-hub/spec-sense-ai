from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).parent / "data"

def load_user_profile(file_name: str) -> str:
    df = pd.read_csv(DATA_DIR / file_name, dtype=str)
    return df

def load_product_catalog(file_name: str) -> str:
    df = pd.read_csv(DATA_DIR / file_name, dtype=str)
    return df

USER_PROFILE = load_user_profile("user_profiles.csv")
PRODUCT_CATALOG = load_product_catalog("product_catalog.csv")