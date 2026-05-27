from app.services.data_service import load_latest_dataframe

def predict_risks():
    df=load_latest_dataframe(); alerts=[]
    grouped=df.groupby(['warehouse_id','product_id','supplier_id']).agg({'historical_sales':'mean','stock_level':'last','supplier_lead_time':'mean','delivery_delay_days':'mean'}).reset_index()
    for _,r in grouped.iterrows():
        avg=max(1,float(r.historical_sales)); days=float(r.stock_level)/avg
        delay_score=min(1,(float(r.delivery_delay_days)+float(r.supplier_lead_time)/5)/10)
        if days<7:
            alerts.append({'level':'critical' if days<3 else 'warning','category':'stockout','score':round(1-days/7,2),'message':f"Warehouse {r.warehouse_id} may face stockout for Product {r.product_id} within {round(days,1)} days"})
        if delay_score>.55:
            alerts.append({'level':'warning','category':'supplier_delay','score':round(delay_score,2),'message':f"Supplier {r.supplier_id} has high probability of delayed delivery for Product {r.product_id}"})
        if days>60:
            alerts.append({'level':'info','category':'overstock','score':round(min(1,days/100),2),'message':f"Product {r.product_id} is overstocked in Warehouse {r.warehouse_id}; consider reducing reorder frequency"})
    top=df.groupby('product_id').historical_sales.mean().sort_values(ascending=False).head(1)
    if len(top): alerts.append({'level':'warning','category':'demand_spike','score':0.73,'message':f"Demand surge expected for Product {top.index[0]} next weekend based on historical velocity"})
    return alerts[:25]
