# Drug Side Effects Analysis - Project Summary

## Project Overview

This project analyzes drug side effects and medical conditions using data from drugs.com. The analysis includes data cleaning, preprocessing, exploratory data analysis, and co-occurrence analysis of side effects.

## Final Project Structure

```
drug_side_effects_analysis/
├── data/
│   ├── raw/
│   │   └── drugs_side_effects_drugs_com.csv
│   └── processed/
│       ├── analysis_dashboard.xlsx
│       ├── boolean_features.csv
│       ├── drug_class_counts.csv
│       ├── drugs_side_effects_version2.csv
│       ├── label_encoded.csv
│       ├── medical_condition_counts.csv
│       ├── ml_scaled.csv
│       ├── processed.csv
│       ├── side_effect_counts.csv
│       └── sidepair_counts.csv
├── notebooks/
│   └── Drug_sideEffects_analysis.ipynb
├── reports/
│   └── figures/
├── scripts/
│   └── exports_to_excel.py
├── docs/
│   ├── analysis_process.md
│   ├── api_reference.md
│   ├── contributing.md
│   ├── index.md
│   └── project_structure.md
├── .gitignore
├── LICENSE
├── README.md
├── requirements.txt
└── setup.py
```

## Key Components

### 1. Data Analysis Notebook
- `notebooks/Drug_sideEffects_analysis.ipynb`: Complete analysis pipeline
  - Data loading and inspection
  - Data cleaning and preprocessing
  - Handling missing values
  - Feature engineering
  - Label encoding and scaling
  - Exploratory analysis (counts, plots)
  - Boolean feature extraction
  - Co-occurrence analysis
  - Export of cleaned datasets

### 2. Processed Data Files
- `medical_condition_counts.csv`: Count of drugs per medical condition
- `side_effect_counts.csv`: Frequency of side effects
- `drug_class_counts.csv`: Distribution of drug classes
- `sidepair_counts.csv`: Co-occurrence of side effect pairs
- `analysis_dashboard.xlsx`: Excel file with all analysis results

### 3. Documentation
- `README.md`: Main project documentation
- `docs/`: Complete documentation suite
  - Analysis process documentation
  - API reference
  - Contribution guidelines
  - Project structure documentation

### 4. Installation and Setup
- `requirements.txt`: Python dependencies
- `setup.py`: Package setup file
- `.gitignore`: Git ignore file
- `LICENSE`: MIT License

## Key Findings

- Top medical conditions treated: Pain, Colds & Flu, Acne, Hypertension
- Most common side effects: Hives, difficulty breathing, itching
- Most frequent drug classes: Upper respiratory combinations, Topical acne agents, Topical steroids

## Usage

1. Install dependencies: `pip install -r requirements.txt`
2. Run analysis: Open `notebooks/Drug_sideEffects_analysis.ipynb` in Jupyter
3. Export results: Run `python scripts/exports_to_excel.py`

## Contributing

Contributions are welcome! Please see `docs/contributing.md` for guidelines.

## License

This project is licensed under the MIT License - see the LICENSE file for details.