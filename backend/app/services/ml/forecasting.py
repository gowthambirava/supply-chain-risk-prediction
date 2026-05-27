import pandas as pd, numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error
from app.services.data_service import load_latest_dataframe

def forecast_demand(horizon=30, product_id=None, warehouse_id=None, region=None):
    df=load_latest_dataframe()
    if product_id: df=df[df.product_id==product_id]
    if warehouse_id: df=df[df.warehouse_id==warehouse_id]
    if region: df=df[df.region==region]
    if len(df)<10: raise ValueError('Need at least 10 records for forecasting')
    daily=df.groupby('date',as_index=False).agg({'historical_sales':'sum','promotion':'max','holiday':'max','supplier_lead_time':'mean','stock_level':'sum'})
    daily['day_index']=(daily.date-daily.date.min()).dt.days
    daily['day_of_week']=daily.date.dt.dayofweek
    daily['month']=daily.date.dt.month
    X=daily[['day_index','day_of_week','month','promotion','holiday','supplier_lead_time','stock_level']]
    y=daily['historical_sales']
    model=RandomForestRegressor(n_estimators=120, random_state=42)
    model.fit(X,y)
    pred_train=model.predict(X)
    metrics={'mae':round(float(mean_absolute_error(y,pred_train)),2),'rmse':round(float(np.sqrt(mean_squared_error(y,pred_train))),2),'model':'RandomForestRegressor','methodology':'calendar, promotion, holiday, lead-time and stock-level features'}
    last=daily.date.max(); rows=[]
    last_stock=float(daily.stock_level.iloc[-1]); lead=float(daily.supplier_lead_time.mean())
    for i in range(1,horizon+1):
        d=last+pd.Timedelta(days=i)
        x=pd.DataFrame([{'day_index':int((d-daily.date.min()).days),'day_of_week':d.dayofweek,'month':d.month,'promotion':0,'holiday':1 if d.dayofweek>=5 else 0,'supplier_lead_time':lead,'stock_level':max(0,last_stock-i*2)}])
        val=max(0,float(model.predict(x)[0]))
        rows.append({'date':d.strftime('%Y-%m-%d'),'predicted_demand':round(val,2),'lower_bound':round(val*.86,2),'upper_bound':round(val*1.14,2)})
    return {'forecast':rows,'metrics':metrics,'filters':{'product_id':product_id,'warehouse_id':warehouse_id,'region':region}}
