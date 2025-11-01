# Drug Side Effects Analysis

This project analyzes drug side effects and medical conditions using data from drugs.com. The analysis includes data cleaning, preprocessing, exploratory data analysis, and co-occurrence analysis of side effects.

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

- Handle missing values in text and numerical columns
- Convert data types appropriately
- Remove unnecessary columns
- Extract and process categorical features

### Feature Engineering

- Apply label encoding to categorical variables
- Scale numerical features for machine learning
- Extract boolean features from text data
- Create co-occurrence matrices for side effects

### Modeling

- Frequency analysis of medical conditions
- Side effect occurrence analysis
- Drug class distribution analysis
- Side effect co-occurrence analysis

### Evaluation

- Frequency counts
- Distribution analysis
- Co-occurrence patterns
- Correlation analysis

## Results

The analysis produces several key outputs:

- Medical condition frequency counts (`data/processed/medical_condition_counts.csv`)
- Side effect frequency counts (`data/processed/side_effect_counts.csv`)
- Drug class distribution (`data/processed/drug_class_counts.csv`)
- Side effect co-occurrence pairs (`data/processed/sidepair_counts.csv`)
- Cleaned and processed dataset (`data/processed/drugs_side_effects_version2.csv`)
- Excel dashboard with all results (`data/processed/analysis_dashboard.xlsx`)

Performance metrics and visualizations are saved to `reports/figures/`.

## Requirements

- Python 3.7+
- Jupyter Notebook/Lab
- pandas
- numpy
- scikit-learn
- matplotlib
- openpyxl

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

Please read `CONTRIBUTING.md` and `CODE_OF_CONDUCT.md` for details on our code of conduct and the process for submitting pull requests.

## Contact

For questions or feedback, please open an issue on GitHub.

## Acknowledgements

- Drugs.com for providing the drug information data
- The medical community for contributing reviews and information