import requests
import pandas as pd
import sqlite3
import schedule
import time
from datetime import datetime

def run_pipeline():
    print(f"\n⏰ Pipeline started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # --- EXTRACT ---
    print("🌐 Fetching COVID data...")
    url = "https://disease.sh/v3/covid-19/countries"
    response = requests.get(url)
    
    if response.status_code != 200:
        print("❌ Failed to fetch data")
        return
    
    data = response.json()
    print(f"✅ Fetched data for {len(data)} countries")
    
    # --- TRANSFORM ---
    df = pd.DataFrame(data)
    df = df[["country", "cases", "deaths", "recovered", "active", "population", "continent"]]
    df = df[df["population"] > 0]
    df["death_rate"] = round((df["deaths"] / df["cases"]) * 100, 2)
    df["recovery_rate"] = round((df["recovered"] / df["cases"]) * 100, 2)
    df["cases_per_million"] = round((df["cases"] / df["population"]) * 1_000_000, 2)
    df["fetched_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"✅ Transformed {len(df)} rows")
    
    # --- LOAD ---
    conn = sqlite3.connect("covid_scheduled.db")
    df.to_sql("covid_stats", conn, if_exists="replace", index=False)
    conn.close()
    print("✅ Loaded into database")
    
    # --- REPORT ---
    print("\n📊 Quick summary:")
    print(f"Total countries: {len(df)}")
    print(f"Top country by cases: {df.nlargest(1, 'cases')['country'].values[0]}")
    print(f"Highest death rate: {df.nlargest(1, 'death_rate')['country'].values[0]}")
    print(f"\n✅ Pipeline completed at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 50)

# --- SCHEDULER ---
print("🚀 Scheduler started!")
print("📅 Pipeline will run every 1 minute for demo purposes")
print("💡 In production this would be set to run daily")
print("-" * 50)

# Run immediately once first
run_pipeline()

# Then schedule to run every 1 minute (for demo)
schedule.every(1).minutes.do(run_pipeline)

# Keep the script running
while True:
    schedule.run_pending()
    time.sleep(1)