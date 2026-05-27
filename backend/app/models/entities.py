from sqlalchemy import Column, Integer, String, Float, DateTime, Text
from datetime import datetime
from app.db.session import Base
class Dataset(Base):
    __tablename__='datasets'
    id=Column(Integer, primary_key=True, index=True)
    filename=Column(String, nullable=False)
    rows=Column(Integer, default=0)
    columns=Column(Text, default='')
    created_at=Column(DateTime, default=datetime.utcnow)
class MLJob(Base):
    __tablename__='ml_jobs'
    id=Column(Integer, primary_key=True, index=True)
    job_type=Column(String, nullable=False)
    status=Column(String, default='queued')
    message=Column(Text, default='')
    model_version=Column(String, default='')
    created_at=Column(DateTime, default=datetime.utcnow)
    completed_at=Column(DateTime, nullable=True)
class Alert(Base):
    __tablename__='alerts'
    id=Column(Integer, primary_key=True, index=True)
    level=Column(String, default='info')
    category=Column(String, default='risk')
    message=Column(Text, nullable=False)
    score=Column(Float, default=0.0)
    created_at=Column(DateTime, default=datetime.utcnow)
