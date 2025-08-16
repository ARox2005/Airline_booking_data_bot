import requests, os
from dotenv import load_dotenv
import pandas as pd

load_dotenv()

CLIENT_ID = os.getenv("AMADEUS_CLIENT_ID")
CLIENT_SECRET = os.getenv("AMADEUS_CLIENT_SECRET")

def get_token():
    url = "https://test.api.amadeus.com/v1/security/oauth2/token"
    data = {
        "grant_type": "client_credentials",
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET
    }

    r = requests.post(url, headers={"Content-Type": "application/x-www-form-urlencoded"}, data=data)
    r.raise_for_status()
    print(r.status_code)
    return r.json()["access_token"]

def get_popular_routes(origin="SYD", period="2018-03"):
    token = get_token()
    url = f"https://test.api.amadeus.com/v1/travel/analytics/air-traffic/traveled?originCityCode={origin}&period={period}"
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(url, headers=headers)
    r.raise_for_status()
    return r.json()

def get_flight_prices(origin="SYD", destination="MEL", departure_date="2025-09-01", adults=1):
    token = get_token()
    url = "https://test.api.amadeus.com/v2/shopping/flight-offers"
    params = {
        "originLocationCode": origin,
        "destinationLocationCode": destination,
        "departureDate": departure_date,
        "adults": adults
    }
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(url, headers=headers, params=params)
    r.raise_for_status()
    return r.json()["data"] 
