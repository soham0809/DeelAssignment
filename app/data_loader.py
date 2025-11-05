import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data"

def load_transactions():
    return pd.read_csv(DATA_DIR / "transactions.csv")

def load_users():
    return pd.read_csv(DATA_DIR / "users.csv")
