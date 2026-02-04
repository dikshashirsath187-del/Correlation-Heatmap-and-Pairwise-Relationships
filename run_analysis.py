"""
Student Performance Analysis
Execute this script to run the complete analysis and generate outputs.
The results will be saved in the Jupyter notebook.
"""

# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import json
import base64
from io import BytesIO
import warnings
warnings.filterwarnings('ignore')

# Set display options
pd.set_option('display.max_columns', None)
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette('husl')

print('='*60)
print('STUDENT PERFORMANCE ANALYSIS')
print('='*60)

# Load the dataset
df = pd.read_csv('StudentsPerformance.csv')
print(f'\n[OK] Dataset loaded successfully!')
print(f'  Shape: {df.shape[0]} rows, {df.shape[1]} columns')

# Create a copy for analysis
data = df.copy()

# Add derived columns
data['total_score'] = data['math score'] + data['reading score'] + data['writing score']
data['average_score'] = data['total_score'] / 3

def categorize_performance(avg):
    if avg >= 80:
        return 'Excellent'
    elif avg >= 60:
        return 'Good'
    elif avg >= 40:
        return 'Average'
    else:
        return 'Poor'

data['performance'] = data['average_score'].apply(categorize_performance)
print('[OK] Derived columns created (total_score, average_score, performance)')

# Function to save figure and return base64
def save_and_encode_figure(fig, filename):
    fig.savefig(filename, dpi=150, bbox_inches='tight', facecolor='white')
    print(f'[OK] Saved: {filename}')
    plt.close(fig)

# ========================================
# Generate Visualizations
# ========================================
print('\n--- Generating Visualizations ---\n')

# 1. Correlation Heatmap
correlation_matrix = data[['math score', 'reading score', 'writing score', 'total_score', 'average_score']].corr()
fig, ax = plt.subplots(figsize=(10, 8))
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0, fmt='.3f',
            linewidths=0.5, square=True, cbar_kws={'shrink': 0.8}, ax=ax)
ax.set_title('Correlation Heatmap of Student Scores', fontsize=14, fontweight='bold')
save_and_encode_figure(fig, 'correlation_heatmap.png')

# 2. Score Distribution
fig, axes = plt.subplots(1, 3, figsize=(15, 5))
scores = ['math score', 'reading score', 'writing score']
colors = ['#FF6B6B', '#4ECDC4', '#45B7D1']
for i, (score, color) in enumerate(zip(scores, colors)):
    axes[i].hist(data[score], bins=20, color=color, edgecolor='white', alpha=0.8)
    axes[i].axvline(data[score].mean(), color='black', linestyle='--', linewidth=2, label=f'Mean: {data[score].mean():.1f}')
    axes[i].set_title(f'{score.title()} Distribution', fontsize=12, fontweight='bold')
    axes[i].set_xlabel('Score')
    axes[i].set_ylabel('Frequency')
    axes[i].legend()
plt.tight_layout()
save_and_encode_figure(fig, 'score_distribution.png')

# 3. Gender Comparison
gender_scores = data.groupby('gender')[['math score', 'reading score', 'writing score']].mean()
fig, ax = plt.subplots(figsize=(10, 6))
x = np.arange(len(scores))
width = 0.35
bars1 = ax.bar(x - width/2, gender_scores.loc['male'], width, label='Male', color='#3498db')
bars2 = ax.bar(x + width/2, gender_scores.loc['female'], width, label='Female', color='#e74c3c')
ax.set_xlabel('Subject')
ax.set_ylabel('Average Score')
ax.set_title('Average Scores by Gender', fontsize=14, fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels(['Math', 'Reading', 'Writing'])
ax.legend()
ax.set_ylim(0, 100)
for bar in list(bars1) + list(bars2):
    height = bar.get_height()
    ax.annotate(f'{height:.1f}', xy=(bar.get_x() + bar.get_width() / 2, height),
                xytext=(0, 3), textcoords="offset points", ha='center', va='bottom', fontsize=10)
plt.tight_layout()
save_and_encode_figure(fig, 'gender_comparison.png')

# 4. Parental Education Impact
education_order = ['some high school', 'high school', 'some college', "associate's degree", "bachelor's degree", "master's degree"]
education_scores = data.groupby('parental level of education')['average_score'].mean().reindex(education_order)
fig, ax = plt.subplots(figsize=(12, 6))
colors_edu = plt.cm.viridis(np.linspace(0.2, 0.8, len(education_order)))
bars = ax.barh(education_order, education_scores.values, color=colors_edu)
ax.set_xlabel('Average Score')
ax.set_ylabel('Parental Education Level')
ax.set_title('Impact of Parental Education on Student Performance', fontsize=14, fontweight='bold')
for bar, val in zip(bars, education_scores.values):
    ax.text(val + 0.5, bar.get_y() + bar.get_height()/2, f'{val:.1f}', va='center', fontsize=10)
ax.set_xlim(0, 80)
plt.tight_layout()
save_and_encode_figure(fig, 'parental_education_impact.png')

# 5. Test Preparation Analysis
prep_scores = data.groupby('test preparation course')[['math score', 'reading score', 'writing score', 'average_score']].mean()
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
data.boxplot(column=['math score', 'reading score', 'writing score'], 
             by='test preparation course', ax=axes[0], patch_artist=True)
axes[0].set_title('Score Distribution by Test Prep Status', fontsize=12, fontweight='bold')
axes[0].set_xlabel('Test Preparation Course')
axes[0].set_ylabel('Score')
plt.suptitle('')
prep_counts = data['test preparation course'].value_counts()
colors_prep = ['#FF6B6B', '#4ECDC4']
axes[1].pie(prep_counts, labels=prep_counts.index, autopct='%1.1f%%', colors=colors_prep, startangle=90)
axes[1].set_title('Test Preparation Course Distribution', fontsize=12, fontweight='bold')
plt.tight_layout()
save_and_encode_figure(fig, 'test_prep_analysis.png')

# 6. Lunch Type Impact
lunch_scores = data.groupby('lunch')[['math score', 'reading score', 'writing score', 'average_score']].mean()
fig, ax = plt.subplots(figsize=(10, 6))
x = np.arange(3)
width = 0.35
bars1 = ax.bar(x - width/2, lunch_scores.loc['standard', scores], width, label='Standard', color='#2ecc71')
bars2 = ax.bar(x + width/2, lunch_scores.loc['free/reduced', scores], width, label='Free/Reduced', color='#e67e22')
ax.set_xlabel('Subject')
ax.set_ylabel('Average Score')
ax.set_title('Impact of Lunch Type on Student Performance', fontsize=14, fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels(['Math', 'Reading', 'Writing'])
ax.legend()
ax.set_ylim(0, 100)
for bar in list(bars1) + list(bars2):
    height = bar.get_height()
    ax.annotate(f'{height:.1f}', xy=(bar.get_x() + bar.get_width() / 2, height),
                xytext=(0, 3), textcoords="offset points", ha='center', va='bottom', fontsize=10)
plt.tight_layout()
save_and_encode_figure(fig, 'lunch_type_impact.png')

# 7. Race/Ethnicity Analysis
race_scores = data.groupby('race/ethnicity')[['math score', 'reading score', 'writing score', 'average_score']].mean().sort_values('average_score')
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
colors_race = plt.cm.Set2(np.linspace(0, 1, 5))
race_scores['average_score'].plot(kind='bar', ax=axes[0], color=colors_race)
axes[0].set_title('Average Score by Race/Ethnicity', fontsize=12, fontweight='bold')
axes[0].set_xlabel('Race/Ethnicity Group')
axes[0].set_ylabel('Average Score')
axes[0].set_xticklabels(axes[0].get_xticklabels(), rotation=0)
race_counts = data['race/ethnicity'].value_counts().sort_index()
axes[1].pie(race_counts, labels=race_counts.index, autopct='%1.1f%%', colors=colors_race, startangle=90)
axes[1].set_title('Race/Ethnicity Distribution', fontsize=12, fontweight='bold')
plt.tight_layout()
save_and_encode_figure(fig, 'race_ethnicity_analysis.png')

# 8. Performance Distribution
performance_counts = data['performance'].value_counts()
fig, ax = plt.subplots(figsize=(10, 8))
colors_perf = ['#27ae60', '#2ecc71', '#f39c12', '#e74c3c']
performance_order = ['Excellent', 'Good', 'Average', 'Poor']
performance_sorted = performance_counts.reindex(performance_order)
ax.pie(performance_sorted, labels=performance_sorted.index, autopct='%1.1f%%', 
       colors=colors_perf, startangle=90, explode=[0.05, 0, 0, 0])
ax.set_title('Student Performance Distribution', fontsize=14, fontweight='bold')
plt.tight_layout()
save_and_encode_figure(fig, 'performance_distribution.png')

# 9. Pairplot
pairplot = sns.pairplot(data[['math score', 'reading score', 'writing score', 'gender']], 
                        hue='gender', palette=['#3498db', '#e74c3c'], diag_kind='kde', corner=False)
pairplot.fig.suptitle('Pairwise Relationships Between Scores', y=1.02, fontsize=14, fontweight='bold')
pairplot.fig.savefig('pairplot_scores.png', dpi=150, bbox_inches='tight', facecolor='white')
print('[OK] Saved: pairplot_scores.png')
plt.close()

# ========================================
# Print Key Insights
# ========================================
print('\n' + '='*60)
print('KEY INSIGHTS FROM STUDENT PERFORMANCE ANALYSIS')
print('='*60)

print('\n1. DATASET OVERVIEW:')
print(f'   - Total students: {len(data)}')
print(f'   - Female students: {len(data[data["gender"] == "female"])} ({len(data[data["gender"] == "female"])/len(data)*100:.1f}%)')
print(f'   - Male students: {len(data[data["gender"] == "male"])} ({len(data[data["gender"] == "male"])/len(data)*100:.1f}%)')

print('\n2. AVERAGE SCORES:')
print(f'   - Math: {data["math score"].mean():.2f}')
print(f'   - Reading: {data["reading score"].mean():.2f}')
print(f'   - Writing: {data["writing score"].mean():.2f}')

print('\n3. GENDER COMPARISON:')
print(f'   - Males perform better in Math by {gender_scores.loc["male", "math score"] - gender_scores.loc["female", "math score"]:.2f} points')
print(f'   - Females perform better in Reading by {gender_scores.loc["female", "reading score"] - gender_scores.loc["male", "reading score"]:.2f} points')
print(f'   - Females perform better in Writing by {gender_scores.loc["female", "writing score"] - gender_scores.loc["male", "writing score"]:.2f} points')

print('\n4. TEST PREPARATION IMPACT:')
prep_diff = prep_scores.loc['completed', 'average_score'] - prep_scores.loc['none', 'average_score']
print(f'   - Students who completed test prep score {prep_diff:.2f} points higher on average')
print(f'   - Only {(data["test preparation course"] == "completed").sum()/len(data)*100:.1f}% completed the test preparation course')

print('\n5. LUNCH TYPE IMPACT:')
lunch_diff = lunch_scores.loc['standard', 'average_score'] - lunch_scores.loc['free/reduced', 'average_score']
print(f'   - Students with standard lunch score {lunch_diff:.2f} points higher on average')

print('\n6. PARENTAL EDUCATION IMPACT:')
highest_edu = education_scores.idxmax()
lowest_edu = education_scores.idxmin()
print(f'   - Highest scores: {highest_edu} ({education_scores.max():.2f})')
print(f'   - Lowest scores: {lowest_edu} ({education_scores.min():.2f})')
print(f'   - Difference: {education_scores.max() - education_scores.min():.2f} points')

print('\n7. CORRELATION INSIGHTS:')
print(f'   - Reading & Writing: {correlation_matrix.loc["reading score", "writing score"]:.3f} (very high)')
print(f'   - Math & Reading: {correlation_matrix.loc["math score", "reading score"]:.3f} (high)')
print(f'   - Math & Writing: {correlation_matrix.loc["math score", "writing score"]:.3f} (high)')

print('\n8. PERFORMANCE DISTRIBUTION:')
for perf in performance_order:
    count = performance_counts.get(perf, 0)
    print(f'   - {perf}: {count} students ({count/len(data)*100:.1f}%)')

# Save processed data
data.to_csv('StudentsPerformance_Processed.csv', index=False)
print('\n[OK] Processed data saved: StudentsPerformance_Processed.csv')

print('\n' + '='*60)
print('ANALYSIS COMPLETE!')
print('='*60)
print('\nGenerated files:')
print('  1. correlation_heatmap.png')
print('  2. score_distribution.png')
print('  3. gender_comparison.png')
print('  4. parental_education_impact.png')
print('  5. test_prep_analysis.png')
print('  6. lunch_type_impact.png')
print('  7. race_ethnicity_analysis.png')
print('  8. performance_distribution.png')
print('  9. pairplot_scores.png')
print('  10. StudentsPerformance_Processed.csv')
