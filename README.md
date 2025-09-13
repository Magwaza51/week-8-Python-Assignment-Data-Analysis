# CORD-19 Data Analysis Assignment

## Overview

This project analyzes the CORD-19 metadata dataset, focusing on COVID-19 research papers. It includes data loading, cleaning, exploration, visualization, and a simple Streamlit web app for interactive exploration.

## Files

- `CORD19_analysis.ipynb`: Jupyter notebook with all data analysis, cleaning, and visualizations.
- `app.py`: Streamlit app for interactive data exploration.
- `metadata.csv`: The dataset (not included in repo due to size).

## How to Run

1. Install requirements:
   ```bash
   pip install pandas matplotlib seaborn streamlit
   ```
2. Place `metadata.csv` in the project folder.
3. Run the notebook for step-by-step analysis.
4. Launch the Streamlit app:
   ```bash
   streamlit run app.py
   ```

## Key Steps

- Load and inspect the dataset
- Clean missing values, convert dates, add features
- Analyze publication trends, top journals, word frequencies
- Visualize results with matplotlib/seaborn
- Build an interactive Streamlit dashboard

## Findings

- Most COVID-19 research was published in 2020 and 2021.
- Top journals include those focused on virology and medicine.
- Common title words: "COVID", "pandemic", "SARS", "patients".
- Data sources are diverse, with several major repositories.

## Reflection

- **Challenges:** The dataset is large and contains many missing values. Cleaning and filtering were essential for meaningful analysis. Some columns (e.g., `mag_id`) are mostly empty and were ignored.
- **Learning:** Practiced data wrangling, visualization, and building a simple web app. Gained experience with pandas, matplotlib, seaborn, and Streamlit.

## Author

[Mr M. Magwaza]

---

*This project was completed as part of a Python Frameworks assignment.*
