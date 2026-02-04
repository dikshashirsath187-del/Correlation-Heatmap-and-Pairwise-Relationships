# Student Performance Analysis

A comprehensive data analysis project examining the factors that influence student test scores in math, reading, and writing.

## 📌 Project Overview
This project analyzes a dataset of 1,000 student records to understand how various demographic and socioeconomic factors affect academic performance. The analysis includes data cleaning, descriptive statistics, correlation analysis, and extensive visualization.

## 📂 Dataset
The dataset (`StudentsPerformance.csv`) contains the following attributes for each student:
- **gender**: Male/Female
- **race/ethnicity**: Groups A through E
- **parental level of education**: High school to Master's degree
- **lunch**: Standard or Free/reduced
- **test preparation course**: Completed or None
- **math score**: 0-100
- **reading score**: 0-100
- **writing score**: 0-100

## 🗂️ Project Structure
- `StudentPerformanceAnalysis.ipynb`: Interactive Jupyter Notebook containing the full analysis and embedded outputs.
- `run_analysis.py`: Python script to execute the analysis and generate all visualizations locally.
- `StudentsPerformance_Processed.csv`: Cleaned dataset with added derived columns (total score, average, performance category).
- `*.png`: Generated visualization images (e.g., `correlation_heatmap.png`, `gender_comparison.png`).

## 🛠️ Requirements
To run this project, you need Python installed with the following libraries:
- pandas
- numpy
- matplotlib
- seaborn

You can install them using:
```bash
pip install pandas numpy matplotlib seaborn
```

## 🚀 How to Run
### Option 1: Jupyter Notebook
Open `StudentPerformanceAnalysis.ipynb` in Jupyter Lab, Jupyter Notebook, or VS Code to view the interactive analysis and code.

### Option 2: Python Script
Run the analysis script to generate all outputs and images:
```bash
python run_analysis.py
```

## 📊 Key Findings
- **Correlation**: Reading and writing scores are extremely highly correlated (0.955), while math shows a strong correlation with both (~0.81).
- **Gender**: 
  - Males perform better in **Math** (+5.1 points on average).
  - Females perform better in **Reading** (+7.1 points) and **Writing** (+9.2 points).
- **Test Prep**: Students who completed the test preparation course scored roughly **7.6 points higher** on average than those who didn't.
- **Socioeconomic factors**: 
  - **Lunch Type**: Students with standard lunch scored significantly higher (+8.6 points) than those on free/reduced lunch.
  - **Parental Education**: There is a clear trend where higher parental education levels correlate with higher student scores (a ~10.5 point gap between Master's degree and high school).

## 📈 Visualizations
The project generates several key visualizations:
- **Correlation Heatmap**: Visualizing relationships between different scores.
- **Score Distributions**: Histograms showing the spread of data for each subject.
- **Demographic Comparisons**: Bar charts showing performance differences by gender, race, and parental education.
- **Pairplot**: Pairwise relationships between all numerical variables.
