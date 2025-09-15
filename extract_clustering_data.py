import pandas as pd

# Load the trimmed data
input_file = "trimmed_data.csv"  # Replace with the path to your file
output_file = "combined_fixation_data.csv"

# Read the data
data = pd.read_csv(input_file)

# Extract relevant columns: Fixation X, Fixation Y, and Image Condition
data["Condition"] = data["Image ID"].apply(lambda x: "center" if "center" in x else "thirds")
extracted_data = data[["Fixation point X", "Fixation point Y", "Condition"]]

# Drop rows with missing fixation points
extracted_data = extracted_data.dropna(subset=["Fixation point X", "Fixation point Y"])

# Save to CSV
extracted_data.to_csv(output_file, index=False)

print(f"Extracted data saved to: {output_file}")
