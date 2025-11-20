# task5_python
Task 5 — Data Analysis on CSV Files using Python & Pandas

Python Internship – Task 5

📌 Objective

To analyze sales data from a CSV file using Python, Pandas, and Matplotlib, and generate insights through tables and charts.


---

🛠 Tools & Technologies

Python 3

Pandas

Matplotlib

VS Code / Jupyter Notebook

CSV File (sales.csv)



---

📁 Project Structure

task5_data_analysis/
│── sales.csv
│── tasks_data_analysis.py
│── README.md


---

📥 Dataset Used (sales.csv)

Example columns used in this task:

Date	Product	Units	Price	Total

2025-01-01	Laptop	5	50000	250000
2025-01-01	Mobile	3	15000	45000
2025-01-02	Headphones	10	1500	15000
...	...	...	...	...



---

🧠 What This Task Covers

✔ Load CSV using Pandas
✔ Display raw data
✔ Calculate total sales
✔ Group sales by product
✔ Create bar chart using Matplotlib
✔ Understand basic data insights


---

🧩 Code (tasks_data_analysis.py)

import pandas as pd
import matplotlib.pyplot as plt

# Load CSV file
df = pd.read_csv("sales.csv")

print("\n--- Raw Data ---")
print(df)

# Total Sales by Product
sales_by_product = df.groupby("Product")["Total"].sum()

print("\n--- Sales by Product ---")
print(sales_by_product)

# Plotting graph
plt.figure(figsize=(8, 5))
sales_by_product.plot(kind="bar")
plt.title("Sales Amount by Product")
plt.xlabel("Product")
plt.ylabel("Sales Amount")
plt.tight_layout()
plt.show()


---

▶ How to Run This Project

1️⃣ Create virtual environment

python -m venv venv

2️⃣ Activate environment

Windows CMD:

venv\Scripts\activate

PowerShell:

venv\Scripts\Activate.ps1

3️⃣ Install Dependencies

pip install pandas matplotlib

4️⃣ Run Python File

python tasks_data_analysis.py


---

📊 Output You Will See

✔ Raw Data Table

Shows complete CSV content.

✔ Summary Table

Laptop        300000
Mobile        150000
Headphones     21000

✔ Bar Chart

Displays sales comparison for each product.


---

🏁 Conclusion

In this task, I learned:

How to load and manipulate CSV files using Pandas

Perform grouping and aggregation

Generate visual charts using Matplotlib

Basic data analysis workflow used in real projects
