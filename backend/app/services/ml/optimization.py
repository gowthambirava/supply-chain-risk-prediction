from app.services.data_service import load_latest_dataframe

def inventory_recommendations():
    df=load_latest_dataframe(); rec=[]
    g=df.groupby(['warehouse_id','product_id']).agg({'historical_sales':'mean','stock_level':'last','supplier_lead_time':'mean','unit_price':'mean'}).reset_index()
    for _,r in g.iterrows():
        avg=max(1,float(r.historical_sales)); lead=max(1,float(r.supplier_lead_time))
        safety=round(avg*lead*0.35+avg*3)
        reorder=round(avg*lead+safety)
        current=float(r.stock_level)
        if current<reorder:
            rec.append({'type':'reorder','priority':'high' if current<safety else 'medium','product_id':r.product_id,'warehouse_id':r.warehouse_id,'recommendation':f"Order {max(10, int(reorder-current))} units for Product {r.product_id} at Warehouse {r.warehouse_id}", 'safety_stock':safety,'optimal_reorder_quantity':reorder})
        elif current>reorder*2.5:
            rec.append({'type':'redistribution','priority':'medium','product_id':r.product_id,'warehouse_id':r.warehouse_id,'recommendation':f"Transfer {int((current-reorder)*0.45)} units from Warehouse {r.warehouse_id} to a lower-stock warehouse", 'safety_stock':safety,'optimal_reorder_quantity':reorder})
        else:
            rec.append({'type':'stable','priority':'low','product_id':r.product_id,'warehouse_id':r.warehouse_id,'recommendation':f"Inventory for Product {r.product_id} at Warehouse {r.warehouse_id} is healthy; keep dynamic restocking schedule", 'safety_stock':safety,'optimal_reorder_quantity':reorder})
    return rec[:40]
