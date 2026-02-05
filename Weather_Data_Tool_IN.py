import pandas as pd
from datetime import date, datetime
import meteostat as ms

# ---------------------------------------------------
# Hard-coded coordinates (no geocoding needed)
# ---------------------------------------------------
locations_coords = {
    "Evansville": (37.9716, -87.5711),
    "Fort.Wayne": (41.0793, -85.1394),
    "Gary-Chicago": (41.5934, -87.3464),
    "Indianapolis": (39.7684, -86.1581),
    "South_Bend": (41.6764, -86.2520),
    "Terre_Haute": (39.4667, -87.4139),
}

# Removed geocoding section since coordinates are hard-coded
# from geopy.geocoders import Nominatim
#for city, query in locations.items():
#    loc = geocode(query)
#    if loc:
#        locations_coords[city] = (loc.latitude, loc.longitude)
#        print(f"{city}: {loc.latitude}, {loc.longitude}")
#    else:
#        print(f"Could not geocode {query}.")

# Date range (meteostat 2.x example uses datetime.date)
start_date = date(2021, 1, 1)
today = datetime.today()
end_date = date(today.year, today.month, 1)

all_data = []

for city, (lat, lon) in locations_coords.items():
    print(f"\nProcessing: {city}")

    point = ms.Point(lat, lon)

    # Find nearby stations (limit can be tuned)
    stations = ms.stations.nearby(point, limit=6)

    # Pull daily time series from those stations
    ts = ms.daily(stations, start_date, end_date)

    # Interpolate to your point and fetch as DataFrame
    df = ms.interpolate(ts, point).fetch()

    if df is None or df.empty:
        print(f"  No data returned for {city}.")
        continue

    df = df.reset_index().rename(columns={"time": "Date"})
    df["Location"] = city

    all_data.append(df)
    print(f"  Retrieved {len(df)} records for {city}.")

if all_data:
    final_df = pd.concat(all_data, ignore_index=True)
    final_df.to_csv("weather_data_all_locations.csv", index=False)
    print("\nSaved to weather_data_all_locations.csv")
else:
    print("No data was retrieved for any location.")
