# Data Analysis & Visualization System

A modular Python system for statistical analysis and data visualization using NumPy and Matplotlib.

## 📋 Features

- **Statistical Analysis**: Mean, standard deviation, min, max, quartiles
- **Data Cleaning**: detect outliers
- **Normalization**: Min-max scaling for numerical data
- **Correlation Analysis**: Compute correlation matrices
- **Visualizations**:
  - Histograms for numerical distributions
  - Bar charts for categorical data
  - Boxplots for comparing distributions

## 🛠️ Technologies

- Python 3.8+
- NumPy - Statistical computations
- Matplotlib - Data visualization

## 📦 Installation

1. Clone the repository:
```bash
git clone https://github.com/samerjessy02/data-analysis-visualization-system.git
cd data-analysis-visualization-system
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## 🚀 Quick Start
```python
from dataset import Dataset

# Load dataset
ds = Dataset.read_csv('data/sales.csv', 'data/sales_metadata.csv')

# View basic info
print(f"Shape: {ds.get_shape()}")

# Generate analysis report
ds.analyze('data/analysis.csv')




```

## 📁 Project Structure