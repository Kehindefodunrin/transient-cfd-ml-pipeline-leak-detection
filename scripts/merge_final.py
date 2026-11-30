import pandas as pd
import os

# Step 1: Set folder path
folder_path = r"C:\Users\Kenny\Documents\Research Work\NAICE Paper\CFD Datasets"  # CHANGE THIS

# Step 2: Get all CSV files
csv_files = [file for file in os.listdir(folder_path) if file.endswith(".csv")]

# Step 3: Read and store datasets
dataframes = []

for file in csv_files:
    file_path = os.path.join(folder_path, file)
    df = pd.read_csv(file_path)
    dataframes.append(df)

# Step 4: Merge all datasets
master_dataset = pd.concat(dataframes, ignore_index=True)

# Step 5: Shuffle (permute) the dataset
master_dataset = master_dataset.sample(frac=1, random_state=42)

# Step 6: Reset index after shuffle
master_dataset.reset_index(drop=True, inplace=True)

# Step 7: Save final dataset
output_path = os.path.join(folder_path, "master_dataset.csv")
master_dataset.to_csv(output_path, index=False)

print("Master dataset created successfully!")