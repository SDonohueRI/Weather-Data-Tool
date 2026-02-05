import pandas as pd
from datetime import date, datetime
import meteostat as ms

# ---------------------------------------------------
# Hard-coded coordinates (no geocoding needed)
# ---------------------------------------------------
locations_coords = {
    "Denver": (39.7392, -104.9903),
    "Pueblo": (38.2544, -104.6091),
    "FtCollins": (40.5853, -105.0844),
    "LaJunta": (37.9850, -103.5438),
    "GrandJunction": (39.0639, -108.5506),
    "Leadville": (39.2508, -106.2925),
    "Alamosa": (37.4694, -105.8700),
    "Greeley": (40.4233, -104.7091),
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
