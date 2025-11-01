# API Reference

This document provides documentation for the main functions and classes in the Drug Side Effects Analysis project.

## Export Script

### `scripts/exports_to_excel.py`

Main script for exporting processed data to an Excel dashboard.

#### Functions

##### `export_to_excel()`

Exports processed data to Excel dashboard file.

**Description**: 
Reads multiple CSV files from the processed data directory and exports them to separate sheets in an Excel workbook.

**Parameters**: 
None

**Returns**: 
- `bool`: True if export is successful, False otherwise

**Raises**: 
- `FileNotFoundError`: If any required data file is not found
- `Exception`: For any other unexpected errors

**Example**:
```python
from scripts.exports_to_excel import export_to_excel

success = export_to_excel()
if success:
    print("Export completed successfully")
else:
    print("Export failed")
```

## Main Entry Point

The script can be run directly from the command line:

```bash
python scripts/exports_to_excel.py
```

Or through the installed package entry point:

```bash
export-dashboard
```

## Processed Data Files

### Medical Condition Counts

File: `data/processed/medical_condition_counts.csv`

Contains counts of drugs for each medical condition.

**Columns**:
- `medical_condition` (str): Name of the medical condition
- `count` (int): Number of drugs treating this condition

### Side Effect Counts

File: `data/processed/side_effect_counts.csv`

Contains frequency counts of side effects.

**Columns**:
- `side_effects` (str): Description of the side effect
- `count` (int): Number of occurrences

### Drug Class Counts

File: `data/processed/drug_class_counts.csv`

Contains distribution of drug classes.

**Columns**:
- `drug_classes` (str): Name of the drug class
- `count` (int): Number of drugs in this class

### Side Effect Pair Counts

File: `data/processed/sidepair_counts.csv`

Contains co-occurrence counts of side effect pairs.

**Columns**:
- `side_a` (str): First side effect in the pair
- `side_b` (str): Second side effect in the pair
- `count` (int): Number of times both side effects occur together

## Excel Dashboard

File: `data/processed/analysis_dashboard.xlsx`

Consolidated Excel workbook containing all analysis results in separate sheets:

1. **Medical_Conditions**: Medical condition counts
2. **Side_Effects**: Side effect frequency counts
3. **Drug_Classes**: Drug class distribution
4. **SideEffect_Pairs**: Side effect co-occurrence counts