import pandas as pd
from pvlib.iotools import read_epw
# Python 3 code to read multiple TMYx EPW files for various locations in Colorado
# Dictionary mapping the location names to their respective TMYx EPW file paths.
epw_files = {
    'Denver': 'USA_CO_Denver.Intl.AP.725650_TMY3.epw',
    'Pueblo': 'USA_CO_Pueblo.Mem.AP.724640_TMY3.epw',
    'FtCollins': 'USA_CO_Fort.Collins.AWOS.724769_TMY3.epw',
    'LaJunta': 'USA_CO_La.Junta.Muni.AP.724635_TMY3.epw',
    'GrandJunction': 'USA_CO_Grand.Junction-Walker.Field.724760_TMY3.epw',
    'Hayden': 'USA_CO_Hayden-Yampa.AWOS.725715_TMY3.epw',
    'Leadville': 'USA_CO_Leadville-Lake.County.AP.724673_TMY3.epw',
    'Alamosa': 'USA_CO_Alamosa.Muni.AP.724620_TMY3.epw',
    'Greeley': 'USA_CO_Greeley-Weld.County.AWOS.724768_TMY3.epw'
}

# Dictionary to hold the EPW data for each location.
tmyx_data = {}

# Loop through each EPW file, read the data, and store it in the dictionary.
for city, file_path in epw_files.items():
    try:
        # read_epw returns a tuple: (data, metadata)
        data, metadata = read_epw(file_path)
        # data is a DataFrame with a DateTimeIndex (the typical meteorological year).
        tmyx_data[city] = data
        print(f"Loaded TMYx data for {city}.")
    except Exception as e:
        print(f"Error loading EPW file for {city}: {e}")

# Combine the data from all locations into one DataFrame.
epw_list = []
for city, df in tmyx_data.items():
    # Create a copy and add a 'Location' column with the city name.
    df_copy = df.copy()
    df_copy['Location'] = city
    # Reset the index so the date becomes a column.
    df_copy.reset_index(inplace=True)
    # Rename the default index column to 'Date' (if needed)
    df_copy.rename(columns={'index': 'Date'}, inplace=True)
    epw_list.append(df_copy)

if epw_list:
    combined_epw = pd.concat(epw_list, ignore_index=True)
    # Export the combined data to a CSV file.
    combined_epw.to_csv('combined_tmyx_data.csv', index=False)
    print("Combined TMYx data saved to 'combined_tmyx_data.csv'.")
else:
    print("No TMYx data was loaded.")