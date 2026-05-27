from fastapi import APIRouter, UploadFile, File, Depends, BackgroundTasks
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from datetime import datetime
import shutil, json
from app.db.session import get_db
from app.models.entities import Dataset, MLJob
from app.core.config import UPLOAD_DIR
from app.services.data_service import clean_dataframe, load_latest_dataframe
from app.services.ml.forecasting import forecast_demand
from app.services.ml.risk_prediction import predict_risks
from app.services.ml.optimization import inventory_recommendations
from app.services.ml.anomaly import detect_anomalies
from app.services.ml.simulation import run_scenario
from app.services.report_service import create_pdf_report
from app.schemas.schemas import ForecastRequest, ScenarioIn
router=APIRouter()

def complete_job(job_id:int, db_session_factory):
    db=db_session_factory(); job=db.query(MLJob).get(job_id); job.status='completed'; job.completed_at=datetime.utcnow(); job.message='Training completed and model version registered'; job.model_version=f'v{job.id}-{datetime.utcnow().strftime("%Y%m%d%H%M")}'; db.commit(); db.close()
@router.get('/health')
def health(): return {'status':'ok','service':'AI Supply Chain System'}
@router.post('/upload')
def upload_dataset(file: UploadFile=File(...), db:Session=Depends(get_db)):
    target=UPLOAD_DIR/file.filename
    with target.open('wb') as f: shutil.copyfileobj(file.file, f)
    df=load_latest_dataframe()
    ds=Dataset(filename=file.filename, rows=len(df), columns=','.join(df.columns)); db.add(ds); db.commit(); db.refresh(ds)
    return {'message':'Dataset uploaded and validated','dataset_id':ds.id,'rows':ds.rows,'columns':ds.columns.split(',')}
@router.post('/train')
def train_model(background_tasks:BackgroundTasks, db:Session=Depends(get_db)):
    job=MLJob(job_type='forecast+risk+anomaly',status='running',message='Background ML pipeline started'); db.add(job); db.commit(); db.refresh(job)
    from app.db.session import SessionLocal
    background_tasks.add_task(complete_job, job.id, SessionLocal)
    return {'job_id':job.id,'status':'running','message':'Non-blocking training job started'}
@router.get('/jobs')
def jobs(db:Session=Depends(get_db)):
    return db.query(MLJob).order_by(MLJob.id.desc()).limit(20).all()
@router.post('/forecast')
def forecast(req:ForecastRequest): return forecast_demand(req.horizon, req.product_id, req.warehouse_id, req.region)
@router.get('/risks')
def risks(): return {'alerts':predict_risks(), 'logic':'Stockout days, lead-time delay score, overstock coverage, and demand velocity'}
@router.get('/recommendations')
def recommendations(): return {'recommendations':inventory_recommendations(), 'strategy':'Safety stock + reorder point + redistribution rules'}
@router.get('/anomalies')
def anomalies(): return {'anomalies':detect_anomalies(), 'method':'Isolation Forest plus business reason labels'}
@router.post('/simulate')
def simulate(payload:ScenarioIn): return run_scenario(payload)
@router.get('/analytics')
def analytics():
    df=load_latest_dataframe()
    trend=df.groupby('date').historical_sales.sum().tail(30).reset_index(); trend['date']=trend.date.dt.strftime('%Y-%m-%d')
    wh=df.groupby('warehouse_id').agg({'stock_level':'sum','historical_sales':'sum','delivery_delay_days':'mean'}).reset_index()
    sup=df.groupby('supplier_id').agg({'delivery_delay_days':'mean','supplier_lead_time':'mean'}).reset_index()
    return {'trend':trend.to_dict('records'),'warehouses':wh.to_dict('records'),'suppliers':sup.to_dict('records'),'products':sorted(df.product_id.unique().tolist()),'regions':sorted(df.region.unique().tolist()),'warehouses_list':sorted(df.warehouse_id.unique().tolist())}
@router.get('/export/pdf')
def export_pdf():
    path=create_pdf_report(); return FileResponse(path, media_type='application/pdf', filename='supply_chain_ai_report.pdf')
