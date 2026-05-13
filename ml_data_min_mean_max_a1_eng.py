#!/usr/bin/env python

### minimum, mean and maximum value calculation
### by MJB
### 2025-11-23

"""
Minimum, mean and maximum value calculation pipeline for round specimen dataset.

Automated post-processing workflow for tabular data generated from round specimen analysis. Reads a source CSV file, inserts an identifier column, calculates minimum, mean, and maximum values for numerical columns, appends summary rows, formats selected columns with required precision, and exports the results to CSV and TXT files.

Workflow:
1. Read source CSV file with raw data
2. Insert ID column at the beginning of the table
3. Calculate minimum, mean, and maximum values for data columns
4. Append summary rows to the bottom of the table
5. Format selected columns with required decimal precision
6. Save formatted results to CSV file
7. Prepare aligned text representation of the table
8. Save formatted results to TXT file

External Dependencies:
- pandas

Input files:
- probka_okragla_a1_data_frame_raw_pol.csv

Output files:
- probka_okragla_a1_data_frame_raw_eng_min_mean_max.csv
- probka_okragla_a1_data_frame_raw_eng_min_mean_max.txt

Usage:
python ml_data_min_mean_max_a1_eng.py
"""

# import time module
import time

# record start time
start_time = time.time()

# import other modules
import pandas as pd

# input and output files

# read text file with data
df = pd.read_csv('round_specimen_a1_data_frame_raw_eng.csv')

# outout text file with data
csv_filename = 'round_specimen_a1_data_frame_raw_eng_min_mean_max.csv'
txt_filename = 'round_specimen_a1_data_frame_raw_eng_min_mean_max.txt'

# data preparation

# add a new column at hte beginning of file
df.insert(0, 'ID', range(1, len(df) + 1))

# calculate statistics
data_columns = df.columns[1:]  # wszystkie kolumny oprócz ID

# prepare raws with statistics
min_row = {'ID': 'Min'}
avg_row = {'ID': 'Mean'}
max_row = {'ID': 'Max'}

for col in data_columns:
    min_row[col] = df[col].min()
    avg_row[col] = df[col].mean()
    max_row[col] = df[col].max()

# add raws in the bottom of the file
empty_row = {col: '' for col in df.columns}

df_with_stats = pd.concat([
    df,
    pd.DataFrame([empty_row]),
    pd.DataFrame([min_row]),
    pd.DataFrame([avg_row]),
    pd.DataFrame([max_row])
], ignore_index=True)

# value formatting

# value formats with different accuracy
df_formatted = df_with_stats.copy()

# columns b and c, one decimal place
for col in df_formatted.columns[1:3]:
    df_formatted[col] = df_formatted[col].apply(
        lambda x: f"{x:.1f}" if isinstance(x, (int, float)) else str(x)
    )

# columns from d to l, six decimal place
for col in df_formatted.columns[3:12]:
    df_formatted[col] = df_formatted[col].apply(
        lambda x: f"{x:.6f}" if isinstance(x, (int, float)) else str(x)
    )

# save csv file
df_formatted.to_csv(csv_filename, index=False)

# prepare data for text file
df_display = df_formatted.astype(str)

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
