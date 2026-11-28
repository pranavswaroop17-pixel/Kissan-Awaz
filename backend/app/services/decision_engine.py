import math
from app.models import Context

def compare(context: Context, dataset: dict):
    rows=[]
    for name,price in dataset["prices"].items():
        cost=context.costs.get(name)
        if cost is None or not math.isfinite(cost) or cost<0 or cost>100000000:
            raise ValueError("Enter a valid non-negative transport cost for each market")
        rows.append({"name":name,"price":price,"cost":cost,"net":round(context.quantity*price-cost,2)})
    if context.offer is not None:
        rows.append({"name":"Local trader","price":context.offer,"cost":0,"net":round(context.quantity*context.offer,2)})
    rows.sort(key=lambda row:row["net"],reverse=True)
    baseline=next((row for row in rows if row["name"]==context.market),rows[0])
    return {"context":context.model_dump(),"rows":rows,"best":rows[0],
            "baseline":baseline,"extra":round(rows[0]["net"]-baseline["net"],2),
            "data":dataset,"disclaimer":"Estimated net selling proceeds, not farming profit; excludes commission, grade differences, spoilage and other costs."}
