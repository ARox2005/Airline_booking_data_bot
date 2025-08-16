import pandas as pd
from datetime import datetime

# def process_routes(data):
#     df = pd.DataFrame(data['data'])
#     df["demand"] = df["analytics"].apply(lambda x: x["travelers"]['score'])
#     return df[["destination", "demand"]].sort_values(by="demand", ascending=False)

def process_routes(data, origin, period):
    """
    Process popular routes data from Amadeus API into a DataFrame.
    """
    if "data" not in data or not data["data"]:
        return pd.DataFrame(columns=["origin", "destination", "period", "demand"])
    
    df = pd.DataFrame(data["data"])
    df["demand"] = df["analytics"].apply(lambda x: x["travelers"]["score"])
    df["origin"] = origin
    df["period"] = period
    
    return df[["origin", "destination", "period", "demand"]]

def process_prices(data, origin, destination):
    """
    Process flight prices data from Amadeus API into a DataFrame.
    """
    if not data:
        return pd.DataFrame(columns=["origin", "destination", "period", "price"])
    
    records = []
    for offer in data:
        try:
            price = float(offer["price"]["total"])
            departure_date = offer["itineraries"][0]["segments"][0]["departure"]["at"]
            period = departure_date.split("T")[0]  # Use YYYY-MM-DD as period
            records.append({
                "origin": origin,
                "destination": destination,
                "period": period,
                "price": price
            })
        except Exception as e:
            print(f"Error processing offer: {e}")
            continue
    
    return pd.DataFrame(records, columns=["origin", "destination", "period", "price"])
