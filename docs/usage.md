# Usage Guide

Detailed instructions on how to use the drug side effects analysis project.

## Running the Complete Analysis

You can run the entire analysis pipeline with a single command:

```bash
python run_analysis.py
```

## Using the Python Modules

The project includes reusable Python modules in the `src/` directory:

### Data Module

```python
from src.data import load_data, clean_data, save_processed_data

# Load the dataset
df = load_data('data/raw/drugs_side_effects_drugs_com.csv')

# Clean the data
df_clean = clean_data(df)

# Save processed data
save_processed_data(df_clean, 'data/processed')
```

### Features Module

```python
from src.features import extract_features, build_feature_matrix, extract_side_effect_pairs

# Extract boolean features
df_features = extract_features(df_clean)

# Build feature matrix for machine learning
feature_matrix, feature_names = build_feature_matrix(df_features)

# Extract side effect pairs
side_effect_pairs = extract_side_effect_pairs(df_features)
```

### Models Module

```python
from src.models import train_and_evaluate

# Perform analysis
results = train_and_evaluate(df_features, 'data/processed')
```

## Step-by-Step Analysis with Jupyter Notebooks

The project is organized as a series of Jupyter notebooks that should be run in sequence:

1. `01-setup.ipynb` - Load and inspect the dataset
2. `02-eda.ipynb` - Perform exploratory data analysis
3. `03-preprocessing.ipynb` - Clean and preprocess the data
4. `04-modeling.ipynb` - Analyze side effects and medical conditions
5. `05-report.ipynb` - Generate final visualizations and report

To run the notebooks:

```bash
jupyter lab
```

Or run them individually:

```bash
jupyter notebook notebooks/01-setup.ipynb
```

## Output Files

The analysis generates several output files in the `data/processed/` directory:

- `drugs_side_effects_version2.csv` - Cleaned dataset
- `medical_condition_counts.csv` - Frequency of medical conditions
- `side_effect_counts.csv` - Frequency of side effects
- `drug_class_counts.csv` - Distribution of drug classes
- `sidepair_counts.csv` - Co-occurrence of side effect pairs
- `ml_scaled.csv` - Scaled features for machine learning
- `boolean_features.csv` - Boolean features extracted from text
- `analysis_dashboard.xlsx` - Excel file with all results

Visualizations are saved to `reports/figures/`:

- `correlation_matrix.png` - Correlation matrix of features
- `top_medical_conditions.png` - Bar chart of top medical conditions
- `top_drug_classes.png` - Bar chart of top drug classes
- `ratings_distribution.png` - Histogram of drug ratings