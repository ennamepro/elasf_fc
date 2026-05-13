#!/usr/bin/env python

### ml analysis preparation data
### by MJB
### 2025-11-24

"""
Machine learning data collection pipeline for round specimen.

Automated data extraction and statistical analysis workflow for round specimenswith circumferential notches. Processes text files containing simulation results, extracts triaxiality values, generates histograms, and prepares tabular data for further machine learning applications.

Key Parameters:
- Notch radius (undercut_radius): 1.5-12.0 mm (step 0.5 mm)
- Bar radius (bar_radius): 15.0-26.5 mm (step 0.5 mm)

Workflow:
1. Read text files containing simulation-derived numerical data
2. Extract real numbers stored in scientific notation
3. Select triaxiality values from the extracted sequences
4. Save triaxiality values to auxiliary text files
5. Generate histogram plots for triaxiality distributions
6. Calculate stress concentrator values
7. Derive statistical measures for triaxiality
8. Export summary data in CSV and TXT formats

External Dependencies:
- NumPy
- pandas
- matplotlib
- SciPy
- scikit-learn

Input files (per parameter combination):
- text result files (round_specimen_a1_salome_bar_radius_undercut_radius.txt)

Output files (per parameter combination):
- triaxiality text files (ml_bar_radius_undercut_radius_triax.txt)
- histogram files (round_specimen_a1_salome_bar_radius_undercut_radius_eng.svg)

Global output files:
- round_specimen_a1_data_frame_raw_eng.csv
- round_specimen_a1_data_frame_raw_eng.txt

Usage:
python ml_data_collection_a1_eng.py
"""

# import time module
import time

# record start time
start_time = time.time()

# import other modules
# import subprocess
import re
import numpy as np
import pandas as pd
import statistics
import matplotlib.pyplot as plt
from scipy import stats
from sklearn.preprocessing import StandardScaler

# model folders and subfolders
folder_txts = "round_specimen_a1_salome_txts/round_specimen_a1_salome"
folder_triaxes = "ml_br_ur_triaxes/ml"
folder_histos = "arch_histograms/round_specimen_a1_salome"

# model parameters

# hole radius in mm
undercut_radius_min = 1.5   # 1.5
undercut_radius_max = 12.0  # 12.0
undercut_radius_step = 0.5  # 0.5

# plate_width in mm
bar_radius_min = 15.0  # 15.0
bar_radius_max = 26.5  # 26.5
bar_radius_step = 0.5  # 0.5

# functions

def extract_real_numbers(file_name):
    
    """
    Extracts real numbers from a text file.

    Reads a text file line by line and collects numerical values written in scientific notation. The extracted values are converted to float type and stored in a list.

    Args:
    file_name (str): Path to the input text file.

    Returns:
    list: A list of real numbers found in the file.

    Raises:
    FileNotFoundError: If the input file does not exist.
    """

    numbers = []
    
    try:
        with open(file_name, 'r') as file:
            for line in file:
                
                # use regular expression to find all real numbers in the line
                matches = re.findall(r"[-+]?[0-9]*\.?[0-9]+[eE][-+]?[0-9]+", line)
                for match in matches:
                    
                    # convert the matched string to a float and append it to the list
                    numbers.append(float(match))
    except FileNotFoundError:
        print(f"The file {file_name_source} was not found.")
    
    return numbers

def integer_part(float_num):
    """
    Extracts the integer part of a floating-point number.

    Used in filename generation for data processing workflow with different bar radius and undercut radius combinations.

    Args:
    float_num (float): Input floating-point number.

    Returns:
    int: The integer part of the input number.
    """
    integer_part = int(float_num)
    return integer_part

def fractional_part(float_num):
    """
    Extracts the fractional part of a floating-point number.

    Used in filename generation for data processing workflow with different bar
    radius and undercut radius combinations.

    Args:
    float_num (float): Input floating-point number.

    Returns:
    float: The fractional part of the input number (float_num - int(float_num)).
    """
    integer_part = int(float_num)
    fractional_part = float_num - integer_part
    return fractional_part

# application declarations

# create an empty list to store dictionaries
dictionary_list = []

# standard scaler init
scaler = StandardScaler()

# initialise variables start values
bar_radius = bar_radius_min
undercut_radius = undercut_radius_min

# perform analysis

while bar_radius <= bar_radius_max:
    while undercut_radius <= undercut_radius_max:
        
        # read text file with traxiality
        file_name_source = f"{folder_txts}_{integer_part(bar_radius)}_{str(fractional_part(bar_radius))[2:]}_{integer_part(undercut_radius)}_{str(fractional_part(undercut_radius))[2:]}.txt"
        real_numbers = extract_real_numbers(file_name_source)

        # set fifth numbers - trixiality values    
        every_fifth_number = real_numbers[::5]
        real_numbers_but_one = every_fifth_number[1:]

        # open file to write and write triaxialities
        file_name_auxiliary = f"{folder_triaxes}_{integer_part(bar_radius)}_{str(fractional_part(bar_radius))[2:]}_{integer_part(undercut_radius)}_{str(fractional_part(undercut_radius))[2:]}_triax.txt"
        with open(file_name_auxiliary, 'w') as file:
            # write each number on a new line
            for number in real_numbers_but_one:
                file.write(str(number) + '\n')
        print(f"Numbers saved to {file_name_auxiliary}" + "\n")

        # load data from triaxiality file
        data = np.loadtxt(file_name_auxiliary)

        # plot histogram with customization
        plt.hist(data, bins=100, color='skyblue', edgecolor='black', alpha=0.7)
        plt.xlabel('Triaxiality  -', fontname="Ubuntu", fontsize=11)
        plt.ylabel('Frequency quantity', fontname="Ubuntu", fontsize=11)
        plt.title('Triaxiality histogram', fontname="Ubuntu", fontsize=12)
        plt.grid(True)
        
        # save histogram
        plt.savefig(f"{folder_histos}_{integer_part(bar_radius)}_{str(fractional_part(bar_radius))[2:]}_{integer_part(undercut_radius)}_{str(fractional_part(undercut_radius))[2:]}_eng.svg", format='svg')
        plt.close()
        
        # derive stress concentrator 
        stress_concentrator = 3.04 - 5.42*(2*undercut_radius/(2*bar_radius)) + 6.27*(2*undercut_radius/(2*bar_radius))**2 - 2.89*(2*undercut_radius/(2*bar_radius))**3
        
        # derive statistical measures   
        mean_triax = np.mean(data)
        triax_mode = statistics.mode(data)
        triax_median = np.median(data)
        triax_standard_deviation = np.std(data)
        triax_skew = stats.skew(data)
        triax_kurtosis = stats.kurtosis(data)
        
        # set up dictionary          
        row_dictionary = {"Bar radius": bar_radius, "Undercut radius": undercut_radius, "Stress concentrator": stress_concentrator,
                          "Mean triaxiality": mean_triax, "Triaxiality mode": triax_mode, "Triaxiality median": triax_median,
                          "Triaxiality standard deviation": triax_standard_deviation, "Triaxiality skew": triax_skew,
                          "Triaxiality kurtosis": triax_kurtosis}
        dictionary_list.append(row_dictionary)
               
        undercut_radius += undercut_radius_step
    bar_radius += bar_radius_step
    undercut_radius = undercut_radius_min

# convert list of dictionaries to dataframe
data_frame_raw = pd.DataFrame(dictionary_list)

# derive scalers
scaler.fit(data_frame_raw["Triaxiality skew"].values.reshape(-1,1))
data_frame_raw["Triaxiality skew scaler"] = scaler.transform(data_frame_raw["Triaxiality skew"].values.reshape(-1,1))

scaler.fit(data_frame_raw["Triaxiality kurtosis"].values.reshape(-1,1))
data_frame_raw["Triaxiality kurtosis scaler"] = scaler.transform(data_frame_raw["Triaxiality kurtosis"].values.reshape(-1,1))

# print the dataframe
print(data_frame_raw.head())

with open("round_specimen_a1_data_frame_raw_eng.csv", 'w') as file:
    data_frame_string = data_frame_raw.to_csv(header=True, index=False)
    file.write(data_frame_string)

with open("round_specimen_a1_data_frame_raw_eng.txt", 'w') as file:
    data_frame_string = data_frame_raw.to_string(header=True, index=False)
    file.write(data_frame_string)

# time calculation
end_time = time.time()
print(f'The time of execution of above program is: {end_time-start_time} s')
