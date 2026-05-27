from pathlib import Path
import pandas as pd
from app.core.config import UPLOAD_DIR
REQUIRED = ['date','product_id','warehouse_id','region','historical_sales','stock_level','supplier_lead_time','promotion','holiday','unit_price','supplier_id','delivery_delay_days','operational_cost']
def latest_dataset_path():
    files = sorted(list(UPLOAD_DIR.glob('*.csv')) + list(UPLOAD_DIR.glob('*.xlsx')), key=lambda p:p.stat().st_mtime, reverse=True)
    return files[0] if files else None
def load_latest_dataframe():
    p = latest_dataset_path()
    if not p:
        p = Path(__file__).resolve().parents[3] / 'sample_datasets' / 'supply_chain_sample_180_rows.csv'
    df = pd.read_excel(p) if p.suffix.lower() in ['.xlsx','.xls'] else pd.read_csv(p)
    return clean_dataframe(df)
def clean_dataframe(df: pd.DataFrame):
    df = df.copy()
    df.columns = [c.strip().lower() for c in df.columns]
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError(f'Missing required columns: {missing}')
    df['date'] = pd.to_datetime(df['date'], errors='coerce')
    df = df.dropna(subset=['date','product_id','warehouse_id'])
    for c in ['historical_sales','stock_level','supplier_lead_time','promotion','holiday','unit_price','delivery_delay_days','operational_cost']:
        df[c] = pd.to_numeric(df[c], errors='coerce').fillna(0)
    df['region'] = df['region'].fillna('Unknown')
    df = df.drop_duplicates()
    return df.sort_values('date')
