from app.services.data_service import load_latest_dataframe

def run_scenario(payload):
    df=load_latest_dataframe(); revenue=float((df.historical_sales*df.unit_price).mean()*30)
    base_cost=float(df.operational_cost.mean()*30); shortage=float((df.stock_level < df.historical_sales*7).mean())
    scenario=payload.scenario_type
    demand_factor=1+payload.demand_increase_percent/100
    delay=payload.delay_days
    fuel=1+payload.fuel_cost_increase_percent/100
    if scenario=='supplier_failure':
        return {'scenario':scenario,'revenue_impact':round(-revenue*.18,2),'inventory_shortage_risk':round(min(1, shortage+.35),2),'delivery_delay_days':delay+5,'operational_cost_change':round(base_cost*.12,2),'explanation':'Supplier failure increases lead time, stockout risk, and emergency purchase cost.'}
    if scenario=='increased_seasonal_demand':
        return {'scenario':scenario,'revenue_impact':round(revenue*(demand_factor-1)*.7,2),'inventory_shortage_risk':round(min(1, shortage+.25),2),'delivery_delay_days':delay,'operational_cost_change':round(base_cost*.08,2),'explanation':'Seasonal demand can increase revenue, but shortage risk grows without safety stock.'}
    if scenario=='warehouse_shutdown':
        return {'scenario':scenario,'revenue_impact':round(-revenue*.25,2),'inventory_shortage_risk':round(min(1, shortage+.45),2),'delivery_delay_days':delay+7,'operational_cost_change':round(base_cost*.2,2),'explanation':'Shutdown forces redistribution and creates bottlenecks.'}
    return {'scenario':scenario,'revenue_impact':round(-revenue*.05,2),'inventory_shortage_risk':round(min(1, shortage+.12),2),'delivery_delay_days':delay,'operational_cost_change':round(base_cost*(fuel-1),2),'explanation':'Simulation estimates cost, stockout, and delivery impact using latest dataset averages.'}
