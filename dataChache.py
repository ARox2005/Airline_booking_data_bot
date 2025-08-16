import os
import pandas as pd
from amadeusApi import get_popular_routes, get_flight_prices
from processData import process_routes, process_prices

# Paths
routes_cache_path = "data/routes_cache.csv"
prices_cache_path = "data/prices_cache.csv"
origins_path = "data/origins.csv"

# Load list of origins
if not os.path.exists(origins_path):
    raise FileNotFoundError("Please create data/origins.csv with cityCode column")

origins_df = pd.read_csv(origins_path)
origins = origins_df["cityCode"].tolist()

# Periods we want to cache
periods = ["2017", "2018", "2017-01", "2017-02", "2017-03", "2017-04",
           "2017-W01", "2017-W02", "2017-W03", "2017-W04",
           "2018-W01", "2018-W02", "2018-W03"]

# Initialize CSVs if not present
if os.path.exists(routes_cache_path):
    routes_cache = pd.read_csv(routes_cache_path)
else:
    routes_cache = pd.DataFrame(columns=["origin", "destination", "period", "demand"])

if os.path.exists(prices_cache_path):
    prices_cache = pd.read_csv(prices_cache_path)
else:
    prices_cache = pd.DataFrame(columns=["origin", "destination", "period", "price"])


# ------------------ Fetch & Update Routes ------------------
print("Fetching popular routes...")

for origin in origins:
    for period in periods:
        try:
            data = get_popular_routes(origin, period)
            if not data:
                continue

            df = process_routes(data, origin, period)
            # Append new rows & drop duplicates
            routes_cache = pd.concat([routes_cache, df])
            routes_cache = routes_cache.drop_duplicates(
                subset=["origin", "destination", "period"], keep="last"
            )
        except Exception as e:
            print(f"Error fetching routes for {origin}-{period}: {e}")

# Save updated cache
routes_cache.to_csv(routes_cache_path, index=False)
print(f"✅ Routes cache updated: {len(routes_cache)} rows")


# ------------------ Fetch & Update Prices ------------------
print("Fetching flight prices...")

for origin in origins:
    destinations = routes_cache[routes_cache["origin"] == origin]["destination"].unique()
    for destination in destinations:
        try:
            data = get_flight_prices(origin, destination)
            if not data:
                continue

            df = process_prices(data, origin, destination)
            # Append new rows & drop duplicates
            prices_cache = pd.concat([prices_cache, df])
            prices_cache = prices_cache.drop_duplicates(
                subset=["origin", "destination", "period"], keep="last"
            )
        except Exception as e:
            print(f"Error fetching prices for {origin}-{destination}: {e}")

# Save updated cache
prices_cache.to_csv(prices_cache_path, index=False)
print(f"✅ Prices cache updated: {len(prices_cache)} rows")
