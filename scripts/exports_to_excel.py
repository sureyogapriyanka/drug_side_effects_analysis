"""
Script to export processed data to an Excel dashboard file.

This script reads processed CSV files and exports them to an Excel file
with separate sheets for different data types.
"""

import pandas as pd
import os

# Define paths
PROCESSED_DIR = "../data/processed"
OUTPUT_FILE = os.path.join(PROCESSED_DIR, "analysis_dashboard.xlsx")

def export_to_excel():
    """
    Export processed data to Excel dashboard file.
    
    Reads multiple CSV files from the processed data directory and 
    exports them to separate sheets in an Excel workbook.
    """
    try:
        # Read processed data files
        print("Reading processed data files...")
        
        # Read medical condition counts
        med_counts_path = os.path.join(PROCESSED_DIR, "medical_condition_counts.csv")
        if os.path.exists(med_counts_path):
            med_counts = pd.read_csv(med_counts_path, names=["medical_condition", "count"])
        else:
            raise FileNotFoundError(f"Medical condition counts file not found: {med_counts_path}")
        
        # Read side effect counts
        side_counts_path = os.path.join(PROCESSED_DIR, "side_effect_counts.csv")
        if os.path.exists(side_counts_path):
            side_counts = pd.read_csv(side_counts_path, names=["side_effect", "count"])
        else:
            raise FileNotFoundError(f"Side effect counts file not found: {side_counts_path}")
        
        # Read drug class counts
        drugclass_counts_path = os.path.join(PROCESSED_DIR, "drug_class_counts.csv")
        if os.path.exists(drugclass_counts_path):
            drugclass_counts = pd.read_csv(drugclass_counts_path, names=["drug_class", "count"])
        else:
            raise FileNotFoundError(f"Drug class counts file not found: {drugclass_counts_path}")
        
        # Read side effect pair counts
        pairs_path = os.path.join(PROCESSED_DIR, "sidepair_counts.csv")
        if os.path.exists(pairs_path):
            pairs = pd.read_csv(pairs_path)
        else:
            raise FileNotFoundError(f"Side effect pairs file not found: {pairs_path}")
        
        # Export to Excel with separate sheets
        print(f"Exporting data to Excel file: {OUTPUT_FILE}")
        with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:
            med_counts.to_excel(writer, sheet_name="Medical_Conditions", index=False)
            side_counts.to_excel(writer, sheet_name="Side_Effects", index=False)
            drugclass_counts.to_excel(writer, sheet_name="Drug_Classes", index=False)
            pairs.to_excel(writer, sheet_name="SideEffect_Pairs", index=False)
        
        print(f"Excel dashboard file created successfully at: {OUTPUT_FILE}")
        return True
        
    except FileNotFoundError as e:
        print(f"Error: {e}")
        return False
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return False

if __name__ == "__main__":
    export_to_excel()