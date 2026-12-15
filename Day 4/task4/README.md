# AI Training Week 1 
# Employee Attrition Data Analysis

# Project Overview
Exploratory Data Analysis (EDA) on the IBM HR Analytics Employee Attrition dataset to identify key drivers behind employee turnover.

## Dataset
- **Source:** IBM HR Analytics Employee Attrition & Performance (Kaggle)
- **File:** `data/WA_Fn-UseC_-HR-Employee-Attrition.csv`

## Key Business Questions
1. Which department and job role experience the highest employee attrition rates?
2. How does monthly income compare between employees who left and those who stayed?
3. Does working overtime significantly increase the likelihood of attrition?
4. At what stage of tenure are employees most likely to leave?
5. How do distance from home and job satisfaction scores correlate with turnover?


Employee Attrition Summary


1. Problem

Employees are leaving the company, which costs time and money to replace. We analyzed employee data to find the main reasons people leave.

2. Data

• Source: IBM HR dataset (IBM_data.csv) with 1,470 employees and 35 columns.
• Quality: Clean data with 0 missing values and 0 duplicates.

3. Three Key Insights

1. Sales Leaves Most: Overall attrition is 16.12%, with Sales (20.63%) and Sales Representatives (39.76%) leaving the most.
2. Lower Pay: Employees who left earned $4,787/month on average, while those who stayed earned $6,833/month.
3. Overtime Burnout: Employees working overtime left at 30.53%, compared to just 10.44% for those without overtime.

4. Two Recommendations

1. Increase Entry-Level & Sales Pay: Offer better base pay or bonuses for Sales Representatives and Lab Technicians.
2. Limit Overtime: Balance workloads and hire extra support so employees do not burn out.

5. Limitations

• Snapshot Only: Shows data at one point in time, not changes over time.
• Missing Reasons: Does not include outside job offers or exit interview notes.

## Key Findings Summary
- **Highest Attrition Department:** Sales (**20.63%**)
- **Highest Attrition Role:** Sales Representative (**39.76%**)
- **Overtime Impact:** Employees working overtime leave at nearly **3x** the rate (**30.53%** vs. **10.44%**)

How to Run the Project


1. Clone the Repository

bash
git clone <your-repository-url>
cd <your-project-folder>
Use code with caution.

2. Install Required Libraries

Make sure Python is installed, then install the dependencies:
bash
pip install -r requirements.txt
Use code with caution.
(Or install directly: pip install pandas matplotlib seaborn jupyter nbconvert)

3. Project Files & Data Flow

• employee.csv & employees_1.csv,ibm_data.csv: Raw employee datasets used for analysis and cleaning.
• clean_data.csv: Cleaned dataset generated after removing duplicates, standardizing text, handling missing values, and checking IQR outliers.

4. Run the Scripts & Visuals

1. Run the data cleaning & visualization scripts:bash
python Task1.py
python task3_chart.py
Jupyter notebok - task2_notebook.ibynp
Use code with caution.
(All generated charts—histogram, scatter plot, line chart, box plot, and heatmap—will be saved automatically to reports/figures/.)
2. Open the Jupyter Notebook (optional):bash
jupyter notebook
Use code with caution.
