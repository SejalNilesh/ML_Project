# utils.py - Utility functions

import pandas as pd

def load_dataset(file_path):
    """
    Load and validate the disease dataset
    """
    try:
        df = pd.read_csv(file_path)
        
        # Validate dataset structure
        if 'disease' not in df.columns:
            raise ValueError("Dataset must contain a 'disease' column")
        
        if len(df.columns) < 2:
            raise ValueError("Dataset must contain at least one symptom column besides 'disease'")
        
        print("DATASET LOADED SUCCESSFULLY!")
        print(f"Shape: {df.shape}")
        print(f"Diseases: {len(df['disease'].unique())}")
        print(f"Symptoms: {len(df.columns) - 1}")
        
        return df
        
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        print("Please make sure the dataset file exists in the current directory.")
        return None
    except Exception as e:
        print(f"An error occurred while loading dataset: {e}")
        return None

def display_dataset_info(df):
    """
    Display basic information about the dataset
    """
    if df is not None:
        print(f"\nDataset Information:")
        print(f"  Total records: {len(df)}")
        print(f"  Total diseases: {len(df['disease'].unique())}")
        print(f"  Total symptoms: {len(df.columns) - 1}")
        print(f"  Diseases: {list(df['disease'].unique())}")