# Task-02: Exploratory Data Analysis (EDA)

## Objective

To perform data cleaning and exploratory data analysis (EDA) in order to identify patterns, trends, and relationships within the dataset.

## Dataset

Titanic passenger dataset.
The dataset contains information about passengers such as age, gender, passenger class, fare, and survival status.

## Data Cleaning

- Identified missing values in the dataset.
- Filled missing age values using the median.
- Filled missing embarked values using the mode.
- Ensured the dataset was suitable for analysis.

## Exploratory Data Analysis

The following analyses and visualizations were performed:

- Survival count analysis
- Survival comparison by gender
- Survival comparison by passenger class
- Age distribution analysis

## Output

The following visualizations were generated and saved in the `output/` folder:

- Survival count plot
- Survival by gender plot
- Survival by passenger class plot
- Age distribution histogram

## Tools & Technologies

- Python
- Pandas
- Matplotlib
- Seaborn

## Folder Structure

Task02/
├── data/
│ └── titanic.csv
├── output/
│ ├── survival_count.png
│ ├── survival_by_gender.png
│ ├── survival_by_class.png
│ └── age_distribution.png
├── task02_eda.py
└── README.md

## Key Insights

- Female passengers had a higher survival rate.
- Passengers in higher classes were more likely to survive.
- Age played a significant role in survival probability.

## Conclusion

This task highlights the importance of data cleaning and exploratory analysis in understanding datasets before applying machine learning models.
