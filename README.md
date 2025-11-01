# Drug Side Effects Analysis

This project analyzes drug side effects and medical conditions using data from drugs.com. The analysis includes data cleaning, preprocessing, exploratory data analysis, and co-occurrence analysis of side effects.

## Overview

This project provides a comprehensive analysis of drug side effects and their relationships with medical conditions. By examining a dataset from drugs.com, we identify patterns in side effect occurrences, common medical conditions, and relationships between different side effects. The analysis helps to understand which drugs are associated with specific side effects and medical conditions, providing valuable insights for healthcare professionals and patients.

## Key Findings

Based on the analysis of the drug side effects dataset, we found:

- **Top Medical Conditions**: The most common medical conditions treated by drugs in the dataset
- **Frequent Side Effects**: The most commonly reported side effects across different drugs
- **Drug Class Distribution**: The prevalence of different drug classes in treating various conditions
- **Side Effect Co-occurrence**: Pairs of side effects that commonly occur together, suggesting potential relationships
- **Drug Ratings**: Distribution of user ratings for different drugs and conditions

These findings provide insights into drug safety profiles and can help inform healthcare decisions.

## Dataset

The project uses a dataset of drug information from drugs.com, specifically focusing on side effects and medical conditions. The dataset includes:

- drug_name: Name of the drug
- medical_condition: Medical condition treated
- side_effects: Side effects of the drug
- generic_name: Generic name of the drug
- drug_classes: Class of the drug
- activity: Activity level of the drug
- rx_otc: Prescription or over-the-counter indicator
- pregnancy_category: Pregnancy category classification
- csa: Controlled substance classification
- alcohol: Alcohol interaction indicator
- rating: User rating of the drug
- no_of_reviews: Number of user reviews
- drug_link: Link to the drug information
- medical_condition_url: Link to the medical condition information

The raw dataset is stored in `data/raw/drugs_side_effects_drugs_com.csv`.

## Installation

Clone this repository:

```bash
git clone https://github.com/yourusername/drug-side-effects-analysis.git
cd drug-side-effects-analysis
```

Create a virtual environment (recommended):

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

Install required packages:

```bash
pip install -r requirements.txt
```

## Usage

### Running the Complete Analysis

You can run the entire analysis pipeline with a single command:

```bash
python run_analysis.py
```

### Step-by-Step Analysis with Jupyter Notebooks

The project is organized as a series of Jupyter notebooks that should be run in sequence:

1. `01-setup.ipynb` - Load and inspect the dataset
2. `02-eda.ipynb` - Perform exploratory data analysis
3. `03-preprocessing.ipynb` - Clean and preprocess the data
4. `04-modeling.ipynb` - Train and evaluate machine learning models
5. `05-report.ipynb` - Generate final visualizations and report

To run the notebooks:

```bash
jupyter lab
```

Or run them individually:

```bash
jupyter notebook notebooks/01-setup.ipynb
```

### Using the Python Modules

The project includes reusable Python modules in the `src/` directory:

```python
from src.data import load_data, clean_data
from src.features import extract_features, build_feature_matrix
from src.models import train_and_evaluate
```

See `docs/usage.md` for detailed usage instructions.

## Methodology

### Data Preprocessing

The data preprocessing phase involves several steps to clean and prepare the raw dataset:

- **Loading Data**: The dataset is loaded from a CSV file using pandas with `low_memory=False` to handle large files
- **Column Removal**: Unnecessary columns like `brand_names` are removed from the dataset
- **Duplicate Detection**: Check for and identify duplicate rows in the dataset
- **Data Type Conversion**: Numeric columns such as `rating` and `no_of_reviews` are converted to appropriate numeric types
- **Activity Processing**: The `activity` column is processed by removing whitespace and converting percentages to decimal values
- **Missing Value Handling**: Different strategies are applied for different column types:
  - Binary columns (e.g., `alcohol`) are filled with 0 or 1
  - Text columns (e.g., `side_effects`, `related_drugs`) are filled with "Unknown"
  - Numeric columns are filled with 0
  - Categorical columns are filled with "Unknown"

### Feature Engineering

Feature engineering transforms the cleaned data into formats suitable for analysis:

- **Boolean Feature Extraction**: Binary features are created to indicate the presence of side effects and related drugs
- **Label Encoding**: Categorical variables such as `csa`, `rx_otc`, `generic_name`, `medical_condition`, `pregnancy_category`, and `side_effects` are encoded using sklearn's LabelEncoder
- **Feature Scaling**: Numerical features are standardized using sklearn's StandardScaler to ensure consistent scales
- **Side Effect Pairing**: Pairs of side effects that commonly occur together are extracted by parsing the side effects text and creating combinations

### Analysis

The analysis phase applies various techniques to extract insights from the processed data:

- **Frequency Analysis**: Count-based analysis of medical conditions, side effects, and drug classes to identify the most common occurrences
- **Distribution Analysis**: Examination of how drugs, conditions, and side effects are distributed across the dataset
- **Co-occurrence Analysis**: Identification of side effect pairs that frequently appear together, suggesting potential relationships
- **Correlation Analysis**: Statistical analysis of relationships between different features using correlation matrices
- **Visualization**: Creation of charts and graphs to illustrate key findings

### Evaluation

The evaluation phase measures the results and insights generated from the analysis:

- **Quantitative Metrics**: Frequency counts and distribution statistics
- **Pattern Recognition**: Identification of co-occurrence patterns in side effects
- **Visual Assessment**: Review of generated plots and charts for meaningful insights
- **Result Validation**: Verification of findings through multiple analytical approaches

## Results

The analysis produces several key outputs:

- Medical condition frequency counts (`data/processed/medical_condition_counts.csv`)
- Side effect frequency counts (`data/processed/side_effect_counts.csv`)
- Drug class distribution (`data/processed/drug_class_counts.csv`)
- Side effect co-occurrence pairs (`data/processed/sidepair_counts.csv`)
- Cleaned and processed dataset (`data/processed/drugs_side_effects_version2.csv`)
- Excel dashboard with all results (`data/processed/analysis_dashboard.xlsx`)

Performance metrics and visualizations are saved to `reports/figures/`.

### Key Insights

- Identification of the most common medical conditions treated by drugs
- Analysis of frequently reported side effects
- Understanding of drug class distributions
- Discovery of side effect co-occurrence patterns
- Correlation analysis between different drug features

## Requirements

- Python 3.8+
- Jupyter Notebook/Lab
- pandas >= 1.3.0
- numpy >= 1.21.0
- matplotlib >= 3.4.0
- seaborn >= 0.11.0
- scikit-learn >= 1.0.0
- openpyxl >= 3.0.0

Install all dependencies with:

```bash
pip install -r requirements.txt
```

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## Contact

For questions or feedback, please open an issue on GitHub.

## Acknowledgements

- Drugs.com for providing the drug information data
- The medical community for contributing reviews and information