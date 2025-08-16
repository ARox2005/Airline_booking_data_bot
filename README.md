# ✈️ Airline Booking Market Demand Dashboard  

A **Python + Flask web application** that gathers, processes, and visualizes airline booking market demand data.  
Built for hostels across Australia to monitor travel demand trends, pricing patterns, and popular flight routes.  

---

## 🚀 Features
- **Data Collection**
  - Integrates with the [Amadeus API](https://developers.amadeus.com/) to fetch:
    - Popular flight routes by city and period  
    - Real-time flight pricing offers  
- **Data Processing**
  - Cleans and structures API responses  
  - Extracts actionable insights:  
    - Popular routes  
    - Price trends over time  
    - High-demand locations/periods  
- **Interactive Dashboard**
  - User-friendly Flask web interface  
  - Dynamic dropdowns for **origin, destination, and period**  
  - Auto-updating **Plotly visualizations** (no submit button needed)  
- **Caching Layer**
  - Saves processed routes and prices into CSV caches  
  - Reduces API calls and speeds up dashboard performance  

---

## 🛠️ Tech Stack
- **Backend**: Python, Flask  
- **Data**: Pandas, Amadeus API  
- **Frontend**: HTML, JavaScript, Plotly.js  
- **Storage**: CSV-based caching for routes & prices  

---

## 📊 Example Insights
- Top 10 most popular flight routes for a given month  
- Flight price trends between two cities over time  
- Seasonal travel demand patterns  

---

## ⚡ Getting Started
1. Clone the repo:
   ```bash
   git clone https://github.com/your-username/airline-demand-dashboard.git
   cd airline-demand-dashboard
2. Create `.env` file with your Amadeus API credentials:
   ```env
   AMADEUS_CLIENT_ID=your_id
   AMADEUS_CLIENT_SECRET=your_secret
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
4. Prepare `data/origins.csv` (list of origin city codes)
5. Run the cache updater:
   ```bash
   python dataChache.py
6. Launch the app:
   ```bash
   python app.py
7. Open in browser: http://127.0.0.1:5000/
