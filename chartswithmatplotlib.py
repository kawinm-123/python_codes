import os
import pandas as pd
import matplotlib.pyplot as plt

base_dir = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.getcwd()
csv_path = os.path.join(base_dir, 'employees.csv')

if not os.path.exists(csv_path):
    for root, _, files in os.walk(os.getcwd()):
        if 'employees.csv' in files:
            csv_path = os.path.join(root, 'employees.csv')
            break

df = pd.read_csv(csv_path)
df.columns = df.columns.str.strip().str.lower()

id_col = next((col for col in df.columns if 'id' in col), df.columns[0])
dept_col = next((col for col in df.columns if 'dept' in col or 'department' in col), df.columns[1])
sal_col = next((col for col in df.columns if 'sal' in col), df.columns[-1])

df[sal_col] = pd.to_numeric(df[sal_col].astype(str).str.replace(r'[^\d.]', '', regex=True), errors='coerce')
df = df.dropna(subset=[dept_col, sal_col])

avg_salary = df.groupby(dept_col)[sal_col].mean()

plt.figure(figsize=(8, 5))
bars = plt.bar(avg_salary.index.astype(str), avg_salary.values, color='skyblue', edgecolor='black')
plt.title('Average Salary per Department')
plt.xlabel('Department')
plt.ylabel('Average Salary')

for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, yval, f'{yval:,.2f}', ha='center', va='bottom')

plt.tight_layout()
plt.savefig('1_avg_salary_bar.png')
plt.close()

plt.figure(figsize=(8, 5))
plt.hist(df[sal_col], bins=5, color='lightgreen', edgecolor='black')
plt.title('Salary Distribution')
plt.xlabel('Salary')
plt.ylabel('Frequency')
plt.tight_layout()
plt.savefig('2_salary_histogram.png')
plt.close()

plt.figure(figsize=(8, 5))
for dept, group in df.groupby(dept_col):
    plt.scatter(group[id_col].astype(str), group[sal_col], label=str(dept))

plt.title('Employee ID vs Salary by Department')
plt.xlabel('Employee ID')
plt.ylabel('Salary')
plt.legend(title='Department')
plt.tight_layout()
plt.savefig('3_id_vs_salary_scatter.png')
plt.close()

months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
sales = [12, 15, 14, 18, 22, 25]

plt.figure(figsize=(8, 5))
plt.plot(months, sales, marker='o', linestyle='-', color='coral')
plt.title('Monthly Sales (Jan to Jun)')
plt.xlabel('Month')
plt.ylabel('Sales')
plt.tight_layout()
plt.savefig('4_monthly_sales_line.png')
plt.close()
