import pandas as pd

# Input and output file paths
input_file = "exported_data/SET Data export.CSV"
output_file = "trimmed_data.csv"

# Load the data
data = pd.read_csv(input_file,delimiter=';')

# Drop irrelevant columns
columns_to_remove = ["Computer timestamp", "Sensor", "Export date", "Ungrouped",""]
data = data.drop(columns=columns_to_remove, errors="ignore")

# Filter out rows with unwanted Image IDs
data["Image ID"] = data["Image ID"].astype(str).str.strip()
unwanted_images = ["Folie5", "Folie1", "nan"]
data = data[~data["Image ID"].isin(unwanted_images)]

# Remove rows where Fixation point X or Y is missing (NaN or invalid)
data = data.dropna(subset=["Fixation point X", "Fixation point Y"])
data = data[pd.to_numeric(data["Fixation point X"], errors='coerce').notna()]
data = data[pd.to_numeric(data["Fixation point Y"], errors='coerce').notna()]


data.to_csv(output_file, index=False)

print(f"Trimmed data saved to '{output_file}'")
