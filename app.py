from flask import Flask, render_template, request, jsonify
from amadeusApi import get_popular_routes, get_flight_prices
from processData import process_routes, process_prices
import plotly
import plotly.express as px
import json
import pandas as pd
import os

app = Flask(__name__)

# ------------------ Load Config Data ------------------

# Origins list (from CSV)
origin_df = pd.read_csv("data/origins.csv", low_memory=False)
origins = origin_df['cityCode'].tolist()

# Periods (hardcoded for now)
periods_df = pd.DataFrame({
    "period": [
        "2017", "2018", "2017-01", "2017-02", "2017-03", "2017-04",
        "2017-W01", "2017-W02", "2017-W03", "2017-W04",
        "2018-W01", "2018-W02", "2018-W03"
    ]
})
periods = periods_df["period"].tolist()

# ------------------ Load Cached Data ------------------

routes_cache_path = "data/routes_cache.csv"
prices_cache_path = "data/prices_cache.csv"

if os.path.exists(routes_cache_path):
    routes_df = pd.read_csv(routes_cache_path)
else:
    routes_df = pd.DataFrame(columns=["origin", "destination", "period", "demand"])

if os.path.exists(prices_cache_path):
    prices_df = pd.read_csv(prices_cache_path)
else:
    prices_df = pd.DataFrame(columns=["origin", "destination", "period", "price"])

# Build mapping origin -> destinations (for dropdown)
origin_dest_map = (
    routes_df.groupby("origin")["destination"].apply(lambda x: sorted(set(x))).to_dict()
)


# ------------------ Flask Routes ------------------

@app.route("/", methods=["GET", "POST"])
def index():
    chartJSON = None
    selected_origin = ""
    selected_destination = ""
    selected_period = periods[-1]  # default latest period

    if request.method == "POST":
        selected_origin = request.form.get("origin", "")
        selected_destination = request.form.get("destination", "")
        selected_period = request.form.get("period", "2017-04")

        # Case 1: No origin & no destination -> Top 10 overall routes
        if not selected_origin and not selected_destination:
            df = (
                routes_df[routes_df["period"] == selected_period]
                .groupby(["origin", "destination"])["demand"]
                .sum()
                .reset_index()
                .sort_values("demand", ascending=False)
                .head(10)
            )
            df["route"] = df["origin"] + "-" + df["destination"]
            fig = px.bar(df, x="route", y="demand",
                         title=f"Top 10 Routes in {selected_period}")

        # Case 2: Origin only -> Top 10 routes from origin
        elif selected_origin and not selected_destination:
            df = (
                routes_df[(routes_df["origin"] == selected_origin) &
                          (routes_df["period"] == selected_period)]
                .sort_values("demand", ascending=False)
                .head(10)
            )
            fig = px.bar(df, x="destination", y="demand",
                         title=f"Top 10 Routes from {selected_origin} in {selected_period}")

        # Case 3: Origin + Destination -> Price trend
        elif selected_origin and selected_destination:
            df = (
                prices_df[(prices_df["origin"] == selected_origin) &
                          (prices_df["destination"] == selected_destination)]
                .sort_values("period")
            )
            if df.empty:
                fig = px.scatter(title=f"No price data for {selected_origin}-{selected_destination}")
            else:
                fig = px.line(df, x="period", y="price",
                              title=f"Price Trend {selected_origin}-{selected_destination}")

        chartJSON = json.dumps(fig, cls=plotly.utils.PlotlyJSONEncoder)

    # Get valid destinations for dropdown
    valid_destinations = []
    if selected_origin in origin_dest_map:
        valid_destinations = origin_dest_map[selected_origin]

    return render_template(
        "index.html",
        chartJSON=chartJSON,
        origins=origins,
        periods=periods,
        selected_origin=selected_origin,
        selected_destination=selected_destination,
        selected_period=selected_period,
        valid_destinations=valid_destinations
    )


if __name__ == "__main__":
    app.run(debug=True)
