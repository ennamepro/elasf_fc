#!/usr/bin/env python

### ml support vector regression analysis
### by MJB
### 2025-03-24

"""
Machine learning classification-coefficient analysis pipeline for round specimen.

Automated support vector regression workflow for round specimen data. Reads training data and preprocessed statistical summaries, generates a correlation heat map, prepares predictor and target variables, fits an SVR model, and evaluates model performance using selected regression error metrics.

Workflow:
1. Read training dataset for machine learning analysis
2. Read summary dataset for additional calculations
3. Generate and save correlation heat map
4. Select predictor variables and target variable
5. Split data into training and testing subsets
6. Fit support vector regression model
7. Print model parameters and support vector information
8. Predict target values for the test subset
9. Evaluate model performance with regression metrics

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
- probka_okragla_a1_data_frame_heat_diagram.png

Usage:
python ml_model_classification_coef_a1_eng.py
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
from sklearn import svm
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score

# input files

# read text file with trainig data
data = pd.read_csv("round_specimen_a1_data_frame_raw_eng.csv")

# read file for calculations
df = pd.read_csv('round_specimen_a1_data_frame_raw_eng_min_mean_max.csv')

# output file
csv_filename = 'round_specimen_a1_data_frame_svr_eng_min_mean_max_intr_coef.csv'
txt_filename = 'round_specimen_a1_data_frame_svr_eng_min_mean_max_intr_coef.txt'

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
feature_set = ['Bar radius', 'Undercut radius', 'Mean triaxiality', 'Triaxiality mode',
               'Triaxiality median', 'Triaxiality standard deviation', 'Triaxiality skew',
               'Triaxiality kurtosis', 'Triaxiality skew scaler', 'Triaxiality kurtosis scaler']
feature = data[feature_set] 
target_set = ['Stress concentrator']
target = data[target_set]

# classification model preparation

# split the dataset into training and testing sets
feature_train, feature_test, target_train, target_test = train_test_split(feature, target, test_size=0.2, random_state=10)

# create and fit the SVR model
svr_model = svm.SVR(kernel='rbf', C=20.0, epsilon=0.1)
svr_model.fit(feature_train, target_train.values.ravel())

# print model parameters
print("Model parameters: ", svr_model.get_params())
print("Support vector shape: ", svr_model.support_vectors_.shape)
print("Interceptor: ", svr_model.intercept_)
print("Support vector quantity: ", svr_model.n_support_)
print("Support vectors: ", svr_model.support_vectors_)
print("Indices of support vectors: ", svr_model.support_ )
print("Coefficients of the support vector in the decision function: ", svr_model.dual_coef_, "\n")

# predict on the test set
target_prediction = svr_model.predict(feature_test)

# print analysis factors
print("Mean absolute error (MAE): ", mean_absolute_error(target_test, target_prediction))
print("Mean squared error (MSE): ", mean_squared_error(target_test, target_prediction))
print("Root mean squared error (RMSE): ", np.sqrt(mean_squared_error(target_test, target_prediction)))
print("Coefficient of determination R2: ", r2_score(target_test, target_prediction))

# result table preparation

# result table preparation

# output formatting
df_formatted = df.copy()
df_formatted = df_formatted.fillna('')

# prepare support vectors text - one vector per line
support_vectors_lines = [
    "[" + ", ".join(map(str, vector)) + "]"
    for vector in svr_model.support_vectors_
]
support_vectors_text = "\n".join(support_vectors_lines)

# save csv file
df_formatted.to_csv(csv_filename, index=False, na_rep='')

# append empty line and model parameters to csv file
with open(csv_filename, 'a', encoding='utf-8') as f:
    f.write('\n')
    f.write(f'Model parameters: ,"{svr_model.get_params()}"\n')
    f.write(f'Support vector shape: ,"{svr_model.support_vectors_.shape}"\n')
    f.write(f'Interceptor: ,"{svr_model.intercept_}"\n')
    f.write(f'Support vector quantity: ,"{svr_model.n_support_}"\n')
    f.write('Support vectors: ,""\n')
    for vector_line in support_vectors_lines:
        f.write(f'"{vector_line}"\n')
    f.write(f'Indices of support vectors: ,"{svr_model.support_}"\n')
    f.write(f'Coefficients of the support vector in the decision function: ,"{svr_model.dual_coef_}"\n')

# prepare data for text file
df_display = df_formatted.fillna('').astype(str)

# calculate column width according to headers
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

    f.write('\n')
    f.write(f'Model parameters: {svr_model.get_params()}\n')
    f.write(f'Support vector shape: {svr_model.support_vectors_.shape}\n')
    f.write(f'Interceptor: {svr_model.intercept_}\n')
    f.write(f'Support vector quantity: {svr_model.n_support_}\n')
    f.write('Support vectors:\n')
    for vector_line in support_vectors_lines:
        f.write(f'{vector_line}\n')
    f.write(f'Indices of support vectors: {svr_model.support_}\n')
    f.write(f'Coefficients of the support vector in the decision function: {svr_model.dual_coef_}\n')

# time calculation
end_time = time.time()
print(f'The time of execution of above program is: {end_time-start_time} s')
