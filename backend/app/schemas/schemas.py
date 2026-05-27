from pydantic import BaseModel
from typing import Optional, List, Dict, Any
class JobOut(BaseModel):
    id:int; job_type:str; status:str; message:str; model_version:str=''
    class Config: from_attributes=True
class ScenarioIn(BaseModel):
    scenario_type:str
    product_id:Optional[str]=None
    warehouse_id:Optional[str]=None
    demand_increase_percent:float=20
    delay_days:int=3
    fuel_cost_increase_percent:float=10
class ForecastRequest(BaseModel):
    horizon:int=30
    product_id:Optional[str]=None
    warehouse_id:Optional[str]=None
    region:Optional[str]=None
class GenericResponse(BaseModel):
    ok:bool
    data:Dict[str, Any]
