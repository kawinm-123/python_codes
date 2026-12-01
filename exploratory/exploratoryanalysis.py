import pandas as pd
import numpy as np

df = pd.read_csv('../datacleaning/clean_data.csv')

num_cols = df.select_dtypes(include=[np.number]).columns
summary_stats = df[num_cols].agg(['mean', 'median', 'min', 'max', 'std']).T
print(summary_stats)

group_col = 'department' if 'department' in df.columns else df.select_dtypes(include=['object', 'string']).columns[0]
target_num = 'salary' if 'salary' in df.columns else num_cols[0]

group_comparison = df.groupby(group_col, observed=False).agg(
    count=(target_num, 'count'),
    mean_val=(target_num, 'mean'),
    median_val=(target_num, 'median'),
    min_val=(target_num, 'min'),
    max_val=(target_num, 'max')
).reset_index()
print(group_comparison)

corr_matrix = df[num_cols].corr()
print(corr_matrix)

corr_pairs = corr_matrix.unstack().reset_index()
corr_pairs.columns = ['Var1', 'Var2', 'Correlation']
corr_pairs = corr_pairs[corr_pairs['Var1'] < corr_pairs['Var2']]
corr_pairs['Abs_Corr'] = corr_pairs['Correlation'].abs()
top_3_corr = corr_pairs.sort_values(by='Abs_Corr', ascending=False).head(3)
print(top_3_corr[['Var1', 'Var2', 'Correlation']])

q1_ans = df.groupby(group_col, observed=False)[target_num].mean().idxmax()
q1_val = df.groupby(group_col, observed=False)[target_num].mean().max()
print(f"Q1: Highest average {target_num} is in {q1_ans} ({q1_val:.2f})")

q2_ans = df[group_col].value_counts().idxmax()
q2_val = df[group_col].value_counts().max()
print(f"Q2: Largest group is {q2_ans} with {q2_val} records")

q3_val = (df[target_num] > df[target_num].median()).mean() * 100
print(f"Q3: {q3_val:.2f}% of records are above the median {target_num}")

unique_groups = df[group_col].dropna().unique()
budget_df = pd.DataFrame({
    group_col: unique_groups,
    'annual_budget': np.random.randint(100000, 500000, size=len(unique_groups))
})

merged_df = pd.merge(df, budget_df, on=group_col, how='left')

budget_utilization = merged_df.groupby(group_col, observed=False).agg(
    total_spend=(target_num, 'sum'),
    annual_budget=('annual_budget', 'first')
).reset_index()
budget_utilization['utilization_pct'] = (budget_utilization['total_spend'] / budget_utilization['annual_budget']) * 100
print(budget_utilization)

