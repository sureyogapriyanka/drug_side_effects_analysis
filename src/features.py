"""
Feature extraction and engineering functions for the drug side effects analysis project.
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, StandardScaler
import re
from collections import Counter
import os

def extract_features(df):
    """
    Extract features from the drug side effects dataset.
    
    Parameters:
    df (pandas.DataFrame): Cleaned dataset
    
    Returns:
    pandas.DataFrame: Dataset with extracted features
    """
    # Create a copy for feature extraction
    df_features = df.copy()
    
    # Extract boolean features from text columns
    df_features['has_side_effects'] = df_features['side_effects'].apply(
        lambda x: 0 if x == 'Unknown' else 1
    )
    
    df_features['has_related_drugs'] = df_features['related_drugs'].apply(
        lambda x: 0 if x == 'Unknown' else 1
    )
    
    print("Boolean features extracted.")
    return df_features

def build_feature_matrix(df):
    """
    Build feature matrix for machine learning.
    
    Parameters:
    df (pandas.DataFrame): Dataset with features
    
    Returns:
    tuple: (feature_matrix, feature_names)
    """
    # Apply label encoding to categorical columns
    df_le = df.copy()
    label_encoder = LabelEncoder()
    columns_to_encode = ["csa", "rx_otc", "generic_name", "medical_condition", "pregnancy_category", "side_effects"]
    
    for col in columns_to_encode:
        if col in df_le.columns:
            df_le[col] = df_le[col].astype(str)
            df_le[f"{col}_le"] = label_encoder.fit_transform(df_le[col])
    
    # Feature scaling for machine learning
    ml_columns = ["generic_name_le", "medical_condition_le", "no_of_reviews", "side_effects_le",
                  "rating", "csa_le", "pregnancy_category_le", "rx_otc_le", "alcohol"]
    
    # Filter to only include columns that exist in the dataset
    ml_columns = [col for col in ml_columns if col in df_le.columns]
    
    # Create dataframe with ML features
    df_ml = df_le[ml_columns].copy()
    
    # Apply standard scaling
    scaler = StandardScaler()
    df_ml_scaled = pd.DataFrame(scaler.fit_transform(df_ml), columns=df_ml.columns)
    
    print(f"Feature matrix built with {len(ml_columns)} features.")
    return df_ml_scaled, ml_columns

def extract_side_effect_pairs(df):
    """
    Extract pairs of side effects that commonly occur together.
    
    Parameters:
    df (pandas.DataFrame): Dataset with side effects
    
    Returns:
    pandas.DataFrame: DataFrame with side effect pairs and their counts
    """
    pairs = []
    
    # Process each row to extract side effect pairs
    for idx, row in df.iterrows():
        side_effects = row['side_effects']
        if side_effects != 'Unknown':
            # Simple split by common delimiters
            effects = re.split(r'[;,]', side_effects)
            effects = [effect.strip() for effect in effects if effect.strip()]
            
            # Create pairs
            for i in range(len(effects)):
                for j in range(i+1, len(effects)):
                    pair = tuple(sorted([effects[i], effects[j]]))
                    pairs.append(pair)
    
    # Count pairs
    pair_counts = Counter(pairs)
    
    # Convert to DataFrame
    pair_df = pd.DataFrame([
        {'side_a': pair[0], 'side_b': pair[1], 'count': count}
        for pair, count in pair_counts.items()
    ])
    
    return pair_df.sort_values('count', ascending=False)

def save_feature_data(df, output_dir):
    """
    Save feature data to the output directory.
    
    Parameters:
    df (pandas.DataFrame): Feature data
    output_dir (str): Directory to save the feature data
    
    Returns:
    bool: True if successful, False otherwise
    """
    try:
        os.makedirs(output_dir, exist_ok=True)
        
        # Save medical condition counts
        medical_condition_counts = df['medical_condition'].value_counts().reset_index()
        medical_condition_counts.columns = ['medical_condition', 'count']
        medical_condition_counts_path = os.path.join(output_dir, "medical_condition_counts.csv")
        medical_condition_counts.to_csv(medical_condition_counts_path, index=False)
        
        # Save side effect counts
        side_effect_counts = df['side_effects'].value_counts().reset_index()
        side_effect_counts.columns = ['side_effects', 'count']
        side_effect_counts_path = os.path.join(output_dir, "side_effect_counts.csv")
        side_effect_counts.to_csv(side_effect_counts_path, index=False)
        
        # Save drug class counts
        drug_class_counts = df['drug_classes'].value_counts().reset_index()
        drug_class_counts.columns = ['drug_classes', 'count']
        drug_class_counts_path = os.path.join(output_dir, "drug_class_counts.csv")
        drug_class_counts.to_csv(drug_class_counts_path, index=False)
        
        print("Feature data saved successfully.")
        return True
    except Exception as e:
        print(f"Error saving feature data: {str(e)}")
        return False