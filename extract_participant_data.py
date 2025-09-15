import pandas as pd
import os

# Load the trimmed CSV file
input_file = "trimmed_data.csv"
data = pd.read_csv(input_file)

# Ensure output directory exists
output_dir = "participant_data"
os.makedirs(output_dir, exist_ok=True)

# Process data for each participant
for participant_id, participant_data in data.groupby("Participant ID"):
    # Sort by timestamp to calculate fixation durations
    participant_data = participant_data.sort_values(by="Recording timestamp")
    
    # Calculate fixation durations
    participant_data["Fixation duration"] = participant_data["Recording timestamp"].diff().fillna(0)
    
    # Group by Image ID for AOI calculations
    results = []
    for image_id, image_data in participant_data.groupby("Image ID"):
        # Identify the relevant AOI column for the image
        relevant_aoi_column = f"AOI {image_id}"  # Assumes consistent naming convention
        
        # Check if the AOI column exists
        if relevant_aoi_column not in image_data.columns:
            print(f"Warning: AOI column '{relevant_aoi_column}' not found for image '{image_id}'. Skipping.")
            continue
        
        # Calculate total fixation duration and AOI duration
        total_fixation_duration = image_data["Fixation duration"].sum()
        aoi_duration = image_data.loc[image_data[relevant_aoi_column] == 1, "Fixation duration"].sum()
        
        # Store results
        results.append({
            "Participant ID": participant_id,
            "Image ID": image_id,
            "Total Fixation Duration": total_fixation_duration,
            "AOI Duration": aoi_duration,
        })
    
    # Convert results to DataFrame
    results_df = pd.DataFrame(results)
    
    # Save to CSV for the participant
    output_file = os.path.join(output_dir, f"participant_{participant_id}.csv")
    results_df.to_csv(output_file, index=False)

print(f"CSV files for each participant saved to '{output_dir}'")
