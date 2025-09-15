import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load the participants' answers data
answers_file_path = "exported_data/participants_answers.csv"  # Update the path if needed
answers_data = pd.read_csv(answers_file_path)

# Step 2: Reshape Data for Visualization
reshaped_data = answers_data.set_index("Participant ID").T

# Count the number of "center" and "thirds" responses for each image
response_counts = reshaped_data.apply(pd.Series.value_counts).T
response_counts = response_counts.fillna(0)  # Replace NaN with 0

# Step 3: Create Stacked Bar Plot
plt.figure(figsize=(12, 8))
response_counts.plot(kind="bar", stacked=True, figsize=(12, 8), color=["#1f77b4", "#ff7f0e"])

# Customize the plot
plt.title("Participants' Preferences for Images: Center vs. Thirds", fontsize=16)
plt.ylabel("Responses", fontsize=12)
plt.xlabel("Images", fontsize=12)
plt.xticks(rotation=45, fontsize=10)
plt.legend(title="Preference", labels=["Center", "Thirds"], fontsize=10)
plt.tight_layout()

# Save and display the plot
output_path = "rule_of_thirds_analysis/participants_preferences_stacked_bar.png"
plt.savefig(output_path)
plt.show()

print(f"Plot saved as: {output_path}")
