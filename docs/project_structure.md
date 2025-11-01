# Project Structure Documentation

This document provides a detailed overview of the project structure and the purpose of each component.

## Directory Structure

```
drug_side_effects_analysis/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── reports/
│   └── figures/
├── scripts/
├── docs/
├── README.md
├── LICENSE
├── requirements.txt
├── setup.py
└── .gitignore
```

## Data Directory

### Raw Data
- `data/raw/`: Contains the original dataset from drugs.com
  - `drugs_side_effects_drugs_com.csv`: The main dataset with drug information

### Processed Data
- `data/processed/`: Contains cleaned and processed data files
  - `analysis_dashboard.xlsx`: Excel file with all analysis results in separate sheets
  - `boolean_features.csv`: Boolean features extracted from the dataset
  - `drug_class_counts.csv`: Count of drugs per drug class
  - `drugs_side_effects_version2.csv`: Cleaned version of the main dataset
  - `label_encoded.csv`: Label encoded version of categorical variables
  - `medical_condition_counts.csv`: Count of drugs per medical condition
  - `ml_scaled.csv`: Scaled features for machine learning
  - `processed.csv`: Processed dataset
  - `side_effect_counts.csv`: Frequency count of side effects
  - `sidepair_counts.csv`: Co-occurrence count of side effect pairs

## Notebooks Directory

- `notebooks/Drug_sideEffects_analysis.ipynb`: Main Jupyter notebook containing the complete analysis pipeline:
  - Data loading and inspection
  - Data cleaning and preprocessing
  - Handling missing values
  - Feature engineering
  - Label encoding and scaling
  - Exploratory analysis (counts, plots)
  - Boolean feature extraction
  - Co-occurrence analysis
  - Export of cleaned datasets and Excel workbook

## Reports Directory

- `reports/figures/`: Directory for storing generated figures and visualizations
- `reports/sideEffects_dashboard.pbix`: Power BI dashboard file (if available)

## Scripts Directory

- `scripts/exports_to_excel.py`: Python script to export processed data to Excel dashboard

## Documentation Directory

- `docs/project_structure.md`: This document explaining the project structure

## Root Directory Files

- `README.md`: Main project documentation with setup and usage instructions
- `LICENSE`: MIT License file
- `requirements.txt`: List of Python dependencies
- `setup.py`: Python package setup file for installation
- `.gitignore`: Git ignore file for excluding unnecessary files from version control

## Key Analysis Components

### Data Cleaning Process
1. Removal of unnecessary columns
2. Handling of missing values
3. Data type conversions
4. Standardization of text fields

### Feature Engineering
1. Extraction of boolean features
2. Label encoding of categorical variables
3. Scaling of numerical features
4. Creation of count datasets

### Analysis Components
1. Medical condition analysis
2. Side effect frequency analysis
3. Drug class distribution analysis
4. Side effect co-occurrence analysis
5. Correlation analysis of features

### Output Files
1. Separate CSV files for each analysis component
2. Consolidated Excel dashboard with multiple sheets
3. Visualizations and plots