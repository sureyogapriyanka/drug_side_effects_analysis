"""
Model training and evaluation functions for the drug side effects analysis project.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
from sklearn.preprocessing import LabelEncoder
from collections import Counter
import re

def train_and_evaluate(df, output_dir):
    """
    Perform analysis and generate reports.
    
    Parameters:
    df (pandas.DataFrame): Processed dataset
    output_dir (str): Directory to save results
    
    Returns:
    dict: Analysis results
    """
    # Create output directories
    figures_dir = os.path.join(output_dir, "figures")
    os.makedirs(figures_dir, exist_ok=True)
    
    # Analyze medical condition counts
    medical_condition_counts = df['medical_condition'].value_counts().reset_index()
    medical_condition_counts.columns = ['medical_condition', 'count']
    
    # Save medical condition counts
    medical_condition_counts_path = os.path.join(output_dir, "medical_condition_counts.csv")
    medical_condition_counts.to_csv(medical_condition_counts_path, index=False)
    
    print("Top 10 Medical Conditions:")
    print(medical_condition_counts.head(10))
    
    # Analyze side effect counts
    side_effect_counts = df['side_effects'].value_counts().reset_index()
    side_effect_counts.columns = ['side_effects', 'count']
    
    # Save side effect counts
    side_effect_counts_path = os.path.join(output_dir, "side_effect_counts.csv")
    side_effect_counts.to_csv(side_effect_counts_path, index=False)
    
    print("\nTop 10 Side Effects:")
    print(side_effect_counts.head(10))
    
    # Analyze drug class counts
    drug_class_counts = df['drug_classes'].value_counts().reset_index()
    drug_class_counts.columns = ['drug_classes', 'count']
    
    # Save drug class counts
    drug_class_counts_path = os.path.join(output_dir, "drug_class_counts.csv")
    drug_class_counts.to_csv(drug_class_counts_path, index=False)
    
    print("\nTop 10 Drug Classes:")
    print(drug_class_counts.head(10))
    
    # Extract side effect pairs
    side_effect_pairs = extract_side_effect_pairs(df)
    
    # Save side effect pairs
    side_pairs_path = os.path.join(output_dir, "sidepair_counts.csv")
    side_effect_pairs.to_csv(side_pairs_path, index=False)
    
    print("\nTop 10 Side Effect Pairs:")
    print(side_effect_pairs.head(10))
    
    # Create correlation matrix visualization (if we have numerical features)
    try:
        # Create a copy for label encoding
        df_le = df.copy()
        
        # Apply label encoding to categorical columns for correlation analysis
        label_encoder = LabelEncoder()
        columns_to_encode = ["csa", "rx_otc", "generic_name", "medical_condition", "pregnancy_category", "side_effects"]
        
        for col in columns_to_encode:
            if col in df_le.columns:
                df_le[col] = df_le[col].astype(str)
                df_le[f"{col}_le"] = label_encoder.fit_transform(df_le[col])
        
        # Select numerical columns for correlation
        numerical_columns = [col for col in df_le.columns if df_le[col].dtype in ['int64', 'float64'] and col.endswith('_le')]
        # Add original numerical columns
        original_numerical = ["rating", "no_of_reviews", "activity", "alcohol"]
        for col in original_numerical:
            if col in df_le.columns:
                numerical_columns.append(col)
        
        if len(numerical_columns) > 1:
            correlation_matrix = df_le[numerical_columns].corr()
            
            # Create correlation matrix visualization
            plt.figure(figsize=(12, 10))
            plt.imshow(correlation_matrix.values, cmap='coolwarm', aspect='auto')
            plt.colorbar()
            plt.xticks(range(len(correlation_matrix.columns)), correlation_matrix.columns, rotation=90)
            plt.yticks(range(len(correlation_matrix.index)), correlation_matrix.index)
            plt.title("Correlation Matrix")
            plt.tight_layout()
            correlation_plot_path = os.path.join(figures_dir, "correlation_matrix.png")
            plt.savefig(correlation_plot_path, dpi=300, bbox_inches='tight')
            plt.close()
            print(f"\nCorrelation matrix saved to: {correlation_plot_path}")
    except Exception as e:
        print(f"Warning: Could not create correlation matrix: {str(e)}")
    
    # Prepare results
    results = {
        'medical_conditions_count': len(medical_condition_counts),
        'side_effects_count': len(side_effect_counts),
        'drug_classes_count': len(drug_class_counts),
        'side_effect_pairs_count': len(side_effect_pairs)
    }
    
    return results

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
        if side_effects != 'Unknown' and pd.notna(side_effects):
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
    
    return pair_df.sort_values('count', ascending=False) if not pair_df.empty else pd.DataFrame(columns=['side_a', 'side_b', 'count'])