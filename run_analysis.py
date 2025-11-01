#!/usr/bin/env python3
"""
Main script to run the complete drug side effects analysis pipeline.
"""

import os
import sys
import pandas as pd
from src.data import load_data, clean_data, save_processed_data
from src.features import extract_features, build_feature_matrix, extract_side_effect_pairs, save_feature_data
from src.models import train_and_evaluate

def main():
    """Main function to run the complete analysis pipeline."""
    print("🚀 Starting Drug Side Effects Analysis Pipeline")
    print("=" * 50)
    
    # Define paths
    RAW_DATA_PATH = "data/raw/drugs_side_effects_drugs_com.csv"
    PROCESSED_DIR = "data/processed"
    REPORTS_DIR = "reports"
    FIGURES_DIR = "reports/figures"
    
    # Create output directories
    os.makedirs(PROCESSED_DIR, exist_ok=True)
    os.makedirs(REPORTS_DIR, exist_ok=True)
    os.makedirs(FIGURES_DIR, exist_ok=True)
    
    # Step 1: Load data
    print("\n📁 Step 1: Loading Data")
    df = load_data(RAW_DATA_PATH)
    if df is None:
        print("❌ Failed to load data. Exiting.")
        return 1
    
    # Step 2: Clean data
    print("\n🧼 Step 2: Cleaning Data")
    df_clean = clean_data(df)
    if df_clean is None:
        print("❌ Failed to clean data. Exiting.")
        return 1
    
    # Save processed data
    save_processed_data(df_clean, PROCESSED_DIR)
    
    # Step 3: Extract features
    print("\n⚙️ Step 3: Extracting Features")
    df_features = extract_features(df_clean)
    
    # Save feature data
    save_feature_data(df_features, PROCESSED_DIR)
    
    # Step 4: Build feature matrix
    print("\n📊 Step 4: Building Feature Matrix")
    try:
        feature_matrix, feature_names = build_feature_matrix(df_features)
        print(f"Feature matrix built with shape: {feature_matrix.shape}")
        
        # Save scaled features
        scaled_features_path = os.path.join(PROCESSED_DIR, "ml_scaled.csv")
        feature_matrix.to_csv(scaled_features_path, index=False)
        print(f"Scaled features saved to: {scaled_features_path}")
    except Exception as e:
        print(f"Warning: Could not build feature matrix: {str(e)}")
    
    # Step 5: Extract side effect pairs
    print("\n🔗 Step 5: Extracting Side Effect Pairs")
    try:
        side_effect_pairs = extract_side_effect_pairs(df_features)
        side_pairs_path = os.path.join(PROCESSED_DIR, "sidepair_counts.csv")
        side_effect_pairs.to_csv(side_pairs_path, index=False)
        print(f"Side effect pairs saved to: {side_pairs_path}")
        print(f"Total side effect pairs found: {len(side_effect_pairs)}")
    except Exception as e:
        print(f"Warning: Could not extract side effect pairs: {str(e)}")
    
    # Step 6: Train and evaluate (perform analysis)
    print("\n📈 Step 6: Performing Analysis")
    try:
        results = train_and_evaluate(df_features, PROCESSED_DIR)
        print("\n✅ Analysis Results:")
        print(f"   Medical Conditions: {results['medical_conditions_count']}")
        print(f"   Side Effects: {results['side_effects_count']}")
        print(f"   Drug Classes: {results['drug_classes_count']}")
        print(f"   Side Effect Pairs: {results['side_effect_pairs_count']}")
    except Exception as e:
        print(f"Warning: Analysis encountered an error: {str(e)}")
    
    # Step 7: Export to Excel
    print("\n💾 Step 7: Exporting to Excel Dashboard")
    try:
        export_to_excel(PROCESSED_DIR)
        print("Excel dashboard created successfully.")
    except Exception as e:
        print(f"Warning: Could not create Excel dashboard: {str(e)}")
    
    print("\n🎉 Analysis Pipeline Completed Successfully!")
    print("=" * 50)
    print("\n📁 Output Files Generated:")
    print("   - data/processed/drugs_side_effects_version2.csv")
    print("   - data/processed/medical_condition_counts.csv")
    print("   - data/processed/side_effect_counts.csv")
    print("   - data/processed/drug_class_counts.csv")
    print("   - data/processed/sidepair_counts.csv")
    print("   - data/processed/ml_scaled.csv")
    print("   - data/processed/analysis_dashboard.xlsx")
    print("   - reports/figures/correlation_matrix.png")
    
    return 0

def export_to_excel(processed_dir):
    """
    Export processed data to Excel dashboard.
    
    Parameters:
    processed_dir (str): Directory containing processed data files
    """
    try:
        import openpyxl
        
        # Read processed data files
        print("Reading processed data files...")
        
        # Read medical condition counts
        med_counts_path = os.path.join(processed_dir, "medical_condition_counts.csv")
        if os.path.exists(med_counts_path):
            med_counts = pd.read_csv(med_counts_path)
        else:
            raise FileNotFoundError(f"Medical condition counts file not found: {med_counts_path}")
        
        # Read side effect counts
        side_counts_path = os.path.join(processed_dir, "side_effect_counts.csv")
        if os.path.exists(side_counts_path):
            side_counts = pd.read_csv(side_counts_path)
        else:
            raise FileNotFoundError(f"Side effect counts file not found: {side_counts_path}")
        
        # Read drug class counts
        drugclass_counts_path = os.path.join(processed_dir, "drug_class_counts.csv")
        if os.path.exists(drugclass_counts_path):
            drugclass_counts = pd.read_csv(drugclass_counts_path)
        else:
            raise FileNotFoundError(f"Drug class counts file not found: {drugclass_counts_path}")
        
        # Read side effect pair counts
        pairs_path = os.path.join(processed_dir, "sidepair_counts.csv")
        if os.path.exists(pairs_path):
            pairs = pd.read_csv(pairs_path)
        else:
            raise FileNotFoundError(f"Side effect pairs file not found: {pairs_path}")
        
        # Export to Excel with separate sheets
        output_file = os.path.join(processed_dir, "analysis_dashboard.xlsx")
        print(f"Exporting data to Excel file: {output_file}")
        with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
            med_counts.to_excel(writer, sheet_name="Medical_Conditions", index=False)
            side_counts.to_excel(writer, sheet_name="Side_Effects", index=False)
            drugclass_counts.to_excel(writer, sheet_name="Drug_Classes", index=False)
            pairs.to_excel(writer, sheet_name="SideEffect_Pairs", index=False)
        
        print(f"Excel dashboard file created successfully at: {output_file}")
        
    except ImportError:
        print("openpyxl not installed. Skipping Excel export.")
    except Exception as e:
        print(f"Error exporting to Excel: {str(e)}")
        raise

if __name__ == "__main__":
    sys.exit(main())