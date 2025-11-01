"""
Data loading and cleaning functions for the drug side effects analysis project.
"""

import pandas as pd
import os
import numpy as np

def load_data(filepath):
    """
    Load the drug side effects dataset from a CSV file.
    
    Parameters:
    filepath (str): Path to the CSV file containing the dataset
    
    Returns:
    pandas.DataFrame: Loaded dataset
    """
    try:
        df = pd.read_csv(filepath, low_memory=False)
        print(f"Dataset loaded successfully. Shape: {df.shape}")
        return df
    except FileNotFoundError:
        print(f"Error: File not found at {filepath}")
        return None
    except Exception as e:
        print(f"Error loading dataset: {str(e)}")
        return None

def clean_data(df):
    """
    Clean and preprocess the drug side effects dataset.
    
    Parameters:
    df (pandas.DataFrame): Raw dataset
    
    Returns:
    pandas.DataFrame: Cleaned dataset
    """
    # Make a copy to avoid modifying the original dataset
    df_clean = df.copy()
    
    # Remove unnecessary columns
    columns_to_drop = ["brand_names"]
    for col in columns_to_drop:
        if col in df_clean.columns:
            df_clean.drop(columns=[col], inplace=True)
            print(f"Dropped column: {col}")
    
    # Check for duplicate rows
    duplicates = df_clean.duplicated().sum()
    print(f"Number of duplicate rows: {duplicates}")
    
    # Convert data types for numeric columns
    numeric_columns = ["rating", "no_of_reviews"]
    for col in numeric_columns:
        if col in df_clean.columns:
            df_clean[col] = pd.to_numeric(df_clean[col], errors="coerce")
    
    # Process activity column (convert percentage to decimal)
    if "activity" in df_clean.columns:
        df_clean["activity"] = df_clean["activity"].astype(str).str.replace(r"\s+", "", regex=True).str.rstrip("%")
        df_clean["activity"] = pd.to_numeric(df_clean["activity"], errors="coerce") / 100.0
    
    # Fill missing values appropriately
    # Binary columns (alcohol)
    if "alcohol" in df_clean.columns:
        df_clean["alcohol"] = df_clean["alcohol"].replace({np.nan: 0, "X": 1, "x": 1}).fillna(0).astype(int)
    
    # Text columns (fill with "Unknown")
    text_columns = ["side_effects", "related_drugs"]
    for col in text_columns:
        if col in df_clean.columns:
            df_clean[col] = df_clean[col].fillna("Unknown")
    
    # Numeric columns (fill with 0)
    numeric_fill_columns = ["rating", "no_of_reviews"]
    for col in numeric_fill_columns:
        if col in df_clean.columns:
            df_clean[col] = df_clean[col].fillna(0)
    
    # Categorical columns (fill with "Unknown")
    categorical_columns = ["generic_name", "drug_classes"]
    for col in categorical_columns:
        if col in df_clean.columns:
            df_clean[col] = df_clean[col].fillna("Unknown")
    
    # Other categorical columns
    other_categorical = ["rx_otc", "pregnancy_category"]
    for col in other_categorical:
        if col in df_clean.columns:
            df_clean[col] = df_clean[col].fillna("Unknown")
    
    # Verify no missing values remain
    missing_values = df_clean.isnull().sum().sum()
    print(f"Total missing values after cleaning: {missing_values}")
    
    return df_clean

def save_processed_data(df, output_dir):
    """
    Save the processed dataset to the output directory.
    
    Parameters:
    df (pandas.DataFrame): Processed dataset
    output_dir (str): Directory to save the processed data
    
    Returns:
    bool: True if successful, False otherwise
    """
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "drugs_side_effects_version2.csv")
        df.to_csv(output_path, index=False)
        print(f"Processed dataset saved to: {output_path}")
        return True
    except Exception as e:
        print(f"Error saving processed dataset: {str(e)}")
        return False