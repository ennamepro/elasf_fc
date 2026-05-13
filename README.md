# elasf_fc

Estimation of the limit actual safety factor under fatigue conditions (elasf_fc).

by MJB  
2026-03-21

The purpose of the elasf_fc repository is to determine the limit actual safety factor under fatigue conditions for analysed samples and geometry variants based on stress triaxiality. For this purpose, machine learning (ML) was applied - two tasks - regression and support vector regression. As a result of the analyses, the stress-concentration factor α is obtained, which is used to determine the limit actual safety factor under fatigue conditions δ. See: https://www.astrj.com/pdf-214338-135376?filename=Analysis-of-the-stress-tr.pdf.

The document describes the recommended order for executing programs and preparing data based on the analysis flow diagram presented in the attached diagram - ml_analyses_diagram.pdf.

This project is related to another one - fem_mcip, in which calculations were performed using the finite element method. As a result, a dataset was obtained, including a set of stress triaxiality values, which was used to estimate the stress-concentration factor α.

Note: ```bash ...``` means to use the bash shell.
Note: ```python ...``` means a part of the program in Python language.

### ### ### ### ###
1. Defining the Task and Objective
### ### ### ### ###

1.1. Define the tasks and objectives of the simulation.  
1.2. Establish the basis for actions, including verification and validation of results.  
1.3. Analyze sample data.

### ### ### ### ###
2. Resources
### ### ### ### ###

Note: The resource creation scheme is shown in the ml_analyses_diagram.pdf file.  
Note: If the environment has been prepared according to the recommendations found in the fem_mcip project, points 2.1., 2.2., 2.4.1., 2.4.2., and 2.4.3. can be skipped. Remember to install the scikit-learn library (Appendix A.6).

2.1. Install the required operating system, e.g., Kubuntu.  
2.1.1. Kubuntu: https://cdimage.ubuntu.com/kubuntu/releases/24.04.4/release/.

Note: Version 24.04.4 was used.

2.2. Install the Miniconda environment: https://repo.anaconda.com/miniconda/.

Note: Version py312_24.7.1-0 was used.  
Note: A detailed description of Miniconda installation and configuration can be found in Appendix A.

2.3. Create a main directory, e.g., elasf_fc for analysis purposes. Monitoring of free disk space is required. Data for ML tasks, i.e., text files placed in the round_specimen_a1_salome_txts directory, occupy approximately 1 GB.

Note: Installation in a directory such as home/user/analyses/elasf_fc is recommended - instead of "user" use your data, e.g., "john_smith".

2.4. Install git. Installation of the system version available directly from git resources was chosen.  
2.4.1. Add the git repository:

```bash
sudo add-apt-repository ppa:git-core/ppa
```

2.4.2. Update apt repositories:

```bash
sudo apt update
```

2.4.3. Install git with the command:

```bash
sudo apt install git
```

2.4.4. Downloading resources from GitHub.

```bash
git clone https://github.com/ennamepro/elasf_fc.git
```

2.5. If you don't want to use git, you can manually prepare all required directories, e.g., with the command `mkdir arch_histograms`.  
2.5.1. arch_histograms  
2.5.2. ml_br_ur_triaxes  
2.5.3. round_specimen_a1_salome_txts  

Note: An example of the main directory structure is included in the above GitHub repository.  
Note: Remember to copy all files from the repository to the directory on your computer, including text files in the round_specimen_a1_salome_txts directory.

### ### ### ### ###
3. Preparations
### ### ### ### ###

3.1. The entry point is text data from FEM analyses, which should be collected in a subdirectory of the project's working directory - round_specimen_a1_salome_txts.  
3.2. Before running ML calculations, it is recommended to visualize the stress concentrator to verify the correctness of source results and completeness of input data. The following are used for this purpose:  
- round_specimen_a1_stress_concentrator_mpl_all.py,  
- round_specimen_a1_stress_concentrator_ply_all.py.

3.3. The program `ml_data_collection_a1_eng.py` is used to collect and organize data for further ML processing.  
3.4. The program `ml_data_min_mean_max_a1_eng.py` prepares a summary of descriptive statistics, particularly minimum, mean, and maximum values in columns.  
3.5. The program `ml_model_regression_intr_coef_a1_eng.py` performs the regression task and saves the regression model parameters.  
3.6. The program `ml_model_classification_coef_a1_eng.py` performs the SVR task and allows saving model parameters, including support vectors and decision function coefficients.

### ### ### ### ###
4. Recommendations
### ### ### ### ###

4.1. Input data for ML analyses should come from the `round_specimen_a1_salome_txts` directory. See point 5.2.  
4.2. Intermediate and result datasets are created sequentially by applications collecting data, calculating statistics, and executing regression models.  
4.3. It is recommended to maintain the same order of running programs as in the diagram, since each subsequent stage uses the results of the previous stage.  
4.4. Before starting the analysis, verify the correctness of access paths to data, interpreters, and libraries required by the scripts.  
4.5. To maintain result consistency, it is recommended to perform all steps in one working environment and in the same directory structure.  
4.6. If any stage ends with an error, first verify the completeness of input data generated by the previous stage.

### ### ### ### ###
5. Performing Analyses
### ### ### ### ###

Note: Calculation scheme: ml_analyses_diagram.pdf.

5.1. Begin the analysis.  
5.2. Collect data for ML analyses. For example, copy the `round_specimen_a1_salome_txts` directory from `fem_mcip` analyses.  
5.3. Visualize the stress concentrator.  
5.3.1. Run applications:

```bash
python round_specimen_a1_stress_concentrator_mpl_all.py
python round_specimen_a1_stress_concentrator_ply_all.py
```

5.4. Prepare data for ML analyses.  
5.4.1. Run application:

```bash
python ml_data_collection_a1_eng.py
```

5.5. Calculate minimum, mean, and maximum values in columns.  
5.5.1. Run application:

```bash
python ml_data_min_mean_max_a1_eng.py
```

5.6. Perform regression analysis.  
5.6.1. Run application:

```bash
python ml_model_regression_intr_coef_a1_eng.py
```

5.7. Perform support vector regression analysis.  
5.7.1. Run application:

```bash
python ml_model_classification_coef_a1_eng.py
```

5.8. Subject the obtained results to verification and validation. Use the following resources:  
5.8.1. Visualization of the stress-concentrator factor α - files:
- round_specimen_a1_stress_concentrator.html,  
- round_specimen_a1_stress_concentrator.svg.

5.8.2. Correlation between model coefficients - sample radius, notch radius, and statistical measures - heat map, file:  
- round_specimen_a1_data_frame_heat_diagram_eng.svg.

5.8.3. Histograms of stress triaxiality distribution for each sample - directory: arch_histograms.

5.8.4. Files with columns and rows containing results:  
- round_specimen_a1_data_frame_raw_eng.csv,  
- round_specimen_a1_data_frame_raw_eng.txt,  
- round_specimen_a1_data_frame_raw_eng_min_mean_max.csv,  
- round_specimen_a1_data_frame_raw_eng_min_mean_max.txt,  
- round_specimen_a1_data_frame_reg_eng_min_mean_max_intr_coef.csv,  
- round_specimen_a1_data_frame_reg_eng_min_mean_max_intr_coef.txt,  
- round_specimen_a1_data_frame_svg_eng_min_mean_max_intr_coef.csv,  
- round_specimen_a1_data_frame_svg_eng_min_mean_max_intr_coef.txt.

### ### ### ### ###
Appendix A. Installation and Configuration of Miniconda Environment
### ### ### ### ###

A.1. A complete description of resource access, installation, and configuration can be found here:

https://www.anaconda.com/docs/getting-started/miniconda/install/linux-install#wget

A.2. After downloading the package, e.g., Miniconda3-py312_24.7.1-0-Linux-x86_64.sh, give it execute attribute, e.g., `chmod a+x Miniconda3-py312_24.7.1-0-Linux-x86_64.sh`.

A.3. Run the Miniconda3-py312_24.7.1-0-Linux-x86_64.sh file and complete all steps suggested by the installer.

A.4. Create the required environment with Python 3.11 interpreter.

```bash
conda create -n py311 python=3.11
```

Note: Miniconda environment 26.1.1-1 from 2026-03-04 contains the following Python interpreters: 3.13.12, 3.12.12, 3.11.14, 3.10.19

A.5. Activate the created environment:

```bash
conda activate py311
```

A.6. Install required packages:

```bash
conda install scikit-learn=1.6.1
conda install spyder=6.0.7
```

### ### ### ### ###
Final Note
### ### ### ### ###

This repository is part of a project described, among other places, here: https://www.astrj.com/Analysis-of-the-stress-triaxiality-impact-on-the-fatigue-strength-of-a-structural,214338,0,2.html

If you find it appropriate, mention the use of this repository's resources in your list of sources.
