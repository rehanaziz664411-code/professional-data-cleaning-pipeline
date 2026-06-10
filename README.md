#  Data Cleaning & EDA Pipeline (Python)

A professional **end-to-end data preprocessing pipeline** built using Python, Pandas, and NumPy.  
This project demonstrates real-world **data cleaning, transformation, and exploratory data analysis (EDA)** techniques used in Data Science and Machine Learning workflows.

---

##  Project Overview

This project reads a raw dataset and performs:

- Data exploration (EDA)
- Missing value analysis and handling
- Data type correction
- Categorical cleaning
- Boolean conversion
- Date-time parsing
- Duplicate analysis
- Final clean dataset export

---

##  Tech Stack

- Python 
- Pandas 
- NumPy 

---

##  Project Workflow

### 🔹 Step 1: Import Libraries
Loads required Python libraries for data processing.

### 🔹 Step 2: Load Dataset
Reads dataset using Pandas (`read_csv`).

### 🔹 Step 3: Exploratory Data Analysis (EDA)
- View dataset shape
- Column inspection
- Data types analysis
- Missing values report
- Duplicate detection
- Statistical summary
- Random sampling

### 🔹 Step 4: Data Cleaning
- Clean column names
- Handle numeric columns (missing values → median)
- Handle categorical columns (mode / Unknown)
- Detect and convert boolean columns
- Parse and clean date columns

### 🔹 Step 5: Final Validation
- Check missing values
- Verify corrected data types

### 🔹 Step 6: Export Clean Dataset
Saves final dataset as:


---

##  Key Features

✔ Automated missing value handling  
✔ Smart detection of boolean columns  
✔ Date-time conversion & cleaning  
✔ Categorical normalization  
✔ Full dataset profiling (EDA)  
✔ Ready-to-use ML dataset output  

---

##  Project Structure

data-cleaning-eda-pipeline/
│
├── data_cleaning.py # Main Python script
├── 2.dataset.csv # Raw dataset
├── cleaned_dataset.csv # Output cleaned dataset
└── README.md # Project documentation