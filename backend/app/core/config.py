from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[3]
DATABASE_URL = f"sqlite:///{BASE_DIR / 'supply_chain_ai.db'}"
UPLOAD_DIR = BASE_DIR / 'uploads'
REPORT_DIR = BASE_DIR / 'reports'
MODEL_DIR = BASE_DIR / 'model_versions'
for folder in [UPLOAD_DIR, REPORT_DIR, MODEL_DIR]:
    folder.mkdir(exist_ok=True)
APP_NAME = 'AI-Powered Supply Chain Risk Prediction & Inventory Optimization System'
