import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Step 1: Load and Combine All Participant Data
data_dir = "participant_data"  # Directory containing all participant CSV files

all_data = []

# Load all CSV files in the directory
for file_name in os.listdir(data_dir):
    if file_name.endswith(".csv"):
        file_path = os.path.join(data_dir, file_name)
        participant_data = pd.read_csv(file_path)
        all_data.append(participant_data)

# Combine into a single DataFrame
data = pd.concat(all_data, ignore_index=True)

# Step 2: Preprocess Data
# Add a column to identify whether the image follows "center" or "thirds"
data["Condition"] = data["Image ID"].apply(lambda x: "center" if "center" in x else "thirds")

# Calculate mean AOI Duration for each participant and condition
summary_data = data.groupby(["Participant ID", "Condition"])["AOI Duration"].mean().unstack()

# Ensure Plots Directory Exists
plots_dir = "rule_of_thirds_analysis"
os.makedirs(plots_dir, exist_ok=True)

# Step 3: Grouped Bar Plot - AOI Duration Per Participant
plt.figure(figsize=(12, 8))
summary_data.plot(kind="bar", figsize=(12, 8), width=0.8)

# Customize the plot
plt.title("AOI Duration Comparison: Center vs. Thirds (Per Participant)", fontsize=16)
plt.ylabel("Mean AOI Duration (ms)", fontsize=12)
plt.xlabel("Participant ID", fontsize=12)
plt.xticks(rotation=45)
plt.legend(title="Condition", labels=["Center", "Thirds"], fontsize=10)
plt.tight_layout()

# Save and show the plot
plot_path = os.path.join(plots_dir, "grouped_bar_aoi_duration_per_participant.png")
plt.savefig(plot_path)
plt.show()

print(f"Grouped bar plot saved to {plot_path}")
