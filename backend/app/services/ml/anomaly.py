from sklearn.ensemble import IsolationForest
from app.services.data_service import load_latest_dataframe

def detect_anomalies():
    df=load_latest_dataframe()
    features=df[['historical_sales','stock_level','supplier_lead_time','delivery_delay_days','operational_cost']].fillna(0)
    model=IsolationForest(contamination=0.08, random_state=42)
    pred=model.fit_predict(features)
    scores=-model.score_samples(features)
    out=[]
    for i,(idx,row) in enumerate(df.iterrows()):
        if pred[i]==-1:
            reason='Sudden inventory drop or operational inconsistency'
            if row.delivery_delay_days>5: reason='Delivery route anomaly / bottleneck'
            if row.historical_sales>df.historical_sales.quantile(.95): reason='High-demand spike anomaly'
            out.append({'date':row.date.strftime('%Y-%m-%d'),'product_id':row.product_id,'warehouse_id':row.warehouse_id,'region':row.region,'score':round(float(scores[i]),3),'reason':reason})
    return out[:50]
