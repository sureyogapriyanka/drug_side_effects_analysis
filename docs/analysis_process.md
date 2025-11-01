# Analysis Process Documentation

This document describes the step-by-step analysis process used in the Drug Side Effects Analysis project.

## 1. Data Loading and Inspection

The analysis begins with loading the raw dataset from `data/raw/drugs_side_effects_drugs_com.csv`. Initial inspection includes:
- Checking the shape and structure of the dataset
- Examining the first few rows to understand the data format
- Identifying column names and data types

## 2. Data Cleaning and Preprocessing

### Column Removal
- Unnecessary columns like `brand_names` are removed to reduce data complexity

### Duplicate Detection
- Check for and handle duplicate rows in the dataset

### Data Type Conversion
- Convert numeric columns (`rating`, `no_of_reviews`) to appropriate numeric types
- Process percentage values in the `activity` column
- Clean and standardize text fields

### Missing Value Handling
- Replace NaN values with appropriate defaults:
  - Binary columns (like `alcohol`) are converted to 0/1 values
  - Text columns are filled with "Unknown" where appropriate
  - Numeric columns are filled with 0 where appropriate

## 3. Feature Engineering

### Label Encoding
- Categorical variables are converted to numeric representations using label encoding:
  - `csa`
  - `rx_otc`
  - `generic_name`
  - `medical_condition`
  - `pregnancy_category`
  - `side_effects`

### Feature Scaling
- Numerical features are standardized using StandardScaler for machine learning applications

### Boolean Feature Extraction
- Extract binary features from text fields for easier analysis

## 4. Exploratory Data Analysis

### Count Analysis
- Generate frequency counts for:
  - Medical conditions
  - Side effects
  - Drug classes

### Correlation Analysis
- Analyze relationships between different features
- Generate correlation matrices for numerical features

### Visualization
- Create plots and charts to visualize data distributions
- Generate correlation heatmaps

## 5. Co-occurrence Analysis

### Side Effect Pairing
- Identify pairs of side effects that commonly occur together
- Generate co-occurrence matrices
- Count frequency of side effect pairs

## 6. Data Export

### Processed Data Files
- Save cleaned and processed datasets to `data/processed/` directory
- Generate separate CSV files for different analysis components

### Excel Dashboard
- Consolidate key analysis results into an Excel workbook with multiple sheets:
  - Medical Conditions
  - Side Effects
  - Drug Classes
  - Side Effect Pairs

## 7. Quality Assurance

### Data Validation
- Verify that all missing values have been handled
- Confirm data types are correct
- Check for consistency in categorical values

### Output Verification
- Ensure all processed files are generated correctly
- Validate Excel dashboard structure and content
- Confirm data integrity throughout the analysis pipeline

## Key Outputs

1. **Cleaned Dataset**: `drugs_side_effects_version2.csv`
2. **Label Encoded Data**: `label_encoded.csv`
3. **Scaled Features**: `ml_scaled.csv`
4. **Boolean Features**: `boolean_features.csv`
5. **Count Files**:
   - `medical_condition_counts.csv`
   - `side_effect_counts.csv`
   - `drug_class_counts.csv`
   - `sidepair_counts.csv`
6. **Excel Dashboard**: `analysis_dashboard.xlsx`

This structured approach ensures reproducible analysis and facilitates further research on drug side effects and medical conditions.