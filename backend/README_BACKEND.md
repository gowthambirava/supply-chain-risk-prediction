# Backend Run Steps
```powershell
cd backend
py -3.11 -m venv venv
venv\Scriptsctivate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```
Open: http://127.0.0.1:8000/docs
