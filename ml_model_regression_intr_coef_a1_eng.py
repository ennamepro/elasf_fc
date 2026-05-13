#!/usr/bin/env python

### ml regresion analysis
### by MJB
### 2025-11-23

"""
Machine learning regression and intercept-coefficient extraction pipeline for round specimen.

Automated regression analysis workflow for round specimen data. Reads training data and preprocessed statistical summaries, generates a correlation heat map, performs linear regression based on selected predictors, evaluates the regression model, and exports intercept and coefficient values to CSV and TXT files.

Workflow:
1. Read training dataset for regression analysis
2. Read summary dataset for result extension
3. Generate and save correlation heat map
4. Select predictor variables and target variable
5. Transform predictors for polynomial regression input
6. Split data into training and testing subsets
7. Fit linear regression model and calculate predictions
8. Print model intercept, coefficients, and performance metrics
9. Append intercept and coefficient rows to summary dataset
10. Format result table and export it to CSV and TXT files

External Dependencies:
- NumPy
- pandas
- seaborn
- matplotlib
- scikit-learn

Input files:
- round_specimen_a1_data_frame_raw_eng.csv
- round_specimen_a1_data_frame_raw_eng_min_mean_max.csv

Output files:
- round_specimen_a1_data_frame_heat_diagram_eng.svg
- round_specimen_a1_data_frame_raw_eng_min_mean_max_intr_coef.csv
- round_specimen_a1_data_frame_raw_eng_min_mean_max_intr_coef.txt

Usage:
python ml_model_regression_intr_coef_a1_eng.py
"""

# import time module
import time

# record start time
start_time = time.time()

# import other modules
import numpy as np
import pandas as pd
import seaborn as sns
from matplotlib import pyplot
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score

# input files

# read text file with trainig data
data = pd.read_csv("round_specimen_a1_data_frame_raw_eng.csv")

# read file for calculations
df = pd.read_csv('round_specimen_a1_data_frame_raw_eng_min_mean_max.csv')

# output file
csv_filename = 'round_specimen_a1_data_frame_reg_eng_min_mean_max_intr_coef.csv'
txt_filename = 'round_specimen_a1_data_frame_reg_eng_min_mean_max_intr_coef.txt'

# graphical data analysis

# plot heat map of data
pyplot.figure(figsize=(12, 12))
corr = data.corr()
sns.set_theme(
    font='sans-serif',
    font_scale=1.0,
    rc={'font.sans-serif': ['Ubuntu']}
)
sns_plot=sns.heatmap(corr, cbar=1, square=1, annot=True, annot_kws={'size': 11}, cmap='coolwarm')
sns_plot.figure.savefig('round_specimen_a1_data_frame_heat_diagram_eng.svg', bbox_inches="tight")
       
# prepare data to analysis
X = data[['Bar radius', 'Undercut radius', 'Mean triaxiality', 'Triaxiality mode',
          'Triaxiality median', 'Triaxiality standard deviation',
          'Triaxiality skew', 'Triaxiality kurtosis',
          'Triaxiality skew scaler', 'Triaxiality kurtosis scaler']]
y = data[['Stress concentrator']]

# regression model preparation

# set up ml algorithm 
poly_reg = PolynomialFeatures(1)
X_poly = poly_reg.fit_transform(X)

# set up train and test data
X_train, X_test, y_train, y_test = train_test_split(X_poly, y, test_size=0.25, random_state=0)

# perform analysis
lin_reg = LinearRegression()
lin_reg.fit(X_train, y_train)
predictions = lin_reg.predict(X_test)

# print analysis results
print("Intercept: ", lin_reg.intercept_)
print("Coefficients: ", lin_reg.coef_)

# print analysis factors
print("Mean absolute error (MAE): ", mean_absolute_error(y_test, predictions))
print("Mean squared error (MSE): ", mean_squared_error(y_test, predictions))
print("Root mean squared error (RMSE): ", np.sqrt(mean_squared_error(y_test, predictions)))
print("Coefficient of determination R2: ", r2_score(y_test, predictions))

# prepare regression variables
lin_reg_intercept = lin_reg.intercept_[0]
lin_reg_coef = lin_reg.coef_[0]

# result table preparation

# add empty row to calculation file
empty_row = {col: '' for col in df.columns}
df_extended = pd.concat([df, pd.DataFrame([empty_row])], ignore_index=True)

# add intercept in column b
intercept_row = {col: '' for col in df.columns}
intercept_row['ID'] = 'Intercept'
intercept_row['Bar radius'] = lin_reg_intercept

df_extended = pd.concat([df_extended, pd.DataFrame([intercept_row])], ignore_index=True)

# add intercept in selected columns
coef_row = {col: '' for col in df.columns}
coef_row['ID'] = 'Coef'

# coefficient mapping
coef_mapping = [
    ('Bar radius', 1),                      # coef[1]
    ('Undercut radius', 2),                # coef[2]
    ('Mean triaxiality', 3),               # coef[3]
    ('Triaxiality mode', 4),               # coef[4]
    ('Triaxiality median', 5),             # coef[5]
    ('Triaxiality standard deviation', 6), # coef[6]
    ('Triaxiality skew', 7),               # coef[7]
    ('Triaxiality kurtosis', 8),           # coef[8]
    ('Triaxiality skew scaler', 9),        # coef[9]
    ('Triaxiality kurtosis scaler', 10)    # coef[10]
]

for col_name, coef_idx in coef_mapping:
    coef_row[col_name] = lin_reg_coef[coef_idx]

# empty column d
coef_row['Stress concentrator'] = ''

df_extended = pd.concat([df_extended, pd.DataFrame([coef_row])], ignore_index=True)

# output formatting

# format with six decimal place

df_formatted = df_extended.copy()
for col in df_formatted.columns[1:13]:
    df_formatted[col] = df_formatted[col].apply(
        lambda x: f"{x:.6f}" if isinstance(x, (int, float)) and pd.notna(x) else ('' if pd.isna(x) else str(x))
    )

df_formatted = df_formatted.fillna('')

# save csv file
df_formatted.to_csv(csv_filename, index=False, na_rep='')

# prepare data for text file
df_display = df_formatted.fillna('').astype(str)

# calculate column witdth according to headers
col_widths = {}
for col in df_display.columns:
    col_widths[col] = max(
        len(col),
        df_display[col].str.len().max()
    )

# add header with one space distance
header = " ".join(col.rjust(col_widths[col]) for col in df_display.columns)

# create rows with right adjustment
rows = []
for idx, row in df_display.iterrows():
    row_str = " ".join(str(row[col]).rjust(col_widths[col]) for col in df_display.columns)
    rows.append(row_str)

# save text file
with open(txt_filename, 'w', encoding='utf-8') as f:
    f.write(header + '\n')
    for row in rows:
        f.write(row + '\n')

# time calculation
end_time = time.time()
print(f'The time of execution of above program is: {end_time-start_time} s')
