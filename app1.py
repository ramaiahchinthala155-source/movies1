import pandas as pd
import zipfile

# Path to the zip file
zip_file = "archive.zip"

# Open the zip file
with zipfile.ZipFile(zip_file, 'r') as z:
    
    # Get the CSV file name inside the zip
    csv_file = z.namelist()[0]
    
    # Read the CSV file
    with z.open(csv_file) as f:
        df = pd.read_csv(f)

print("Movie dataset loaded successfully")
print("Total movies:", len(df))


# Function to display movie details
def get_movie_details(movie_name):
    
    result = df[df['title'].str.contains(movie_name, case=False, na=False)]
    
    if result.empty:
        print("Movie not found")
        return
    
    for index, row in result.iterrows():
        print("\n--------------------------------")
        print("Title :", row['title'])
        print("Year :", row['year'])
        print("\nPlot :", row['plot'])
        print("\nInfobox :", row['infobox'])
        print("--------------------------------")


# Take movie name from user
movie = input("Enter movie name: ")

# Show details
get_movie_details(movie)
