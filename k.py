import pandas as pd

# === Step 1: Read your input CSV ===
df = pd.read_csv("synthetic_disease_dataset.csv")  # replace with your CSV file name

# === Step 2: Set target number of samples ===
target_total = 500

# === Step 3: Compute samples per disease ===
num_diseases = df['disease'].nunique()
samples_per_disease = 50

# === Step 4: Sample equally from each disease ===
balanced_samples = df.groupby("disease", group_keys=False).apply(
    lambda x: x.sample(min(len(x), samples_per_disease), random_state=52)
)

# === Step 5: Trim if slightly more than target_total ===
final_df = balanced_samples.sample(n=min(len(balanced_samples), target_total), random_state=52)

# === Step 6: Save the trimmed dataset ===
final_df.to_csv("trimmed_dataset.csv", index=False)

# Optional: print info
print("Trimmed dataset shape:", final_df.shape)
print("Number of unique diseases:", final_df['disease'].nunique())
