import pandas as pd
import numpy as np

df = pd.read_csv('raw_data.csv')

before_rows = len(df)
before_missing = df.isnull().sum().sum()
before_duplicates = df.duplicated().sum()

df = df.drop_duplicates().copy()

text_cols = df.select_dtypes(include=['object', 'string']).columns
for col in text_cols:
    df[col] = df[col].astype(str).str.strip()
    df[col] = df[col].replace({'nan': np.nan, 'None': np.nan, 'NaT': np.nan, '': np.nan})

if 'category_col' in df.columns:
    df['category_col'] = df['category_col'].str.title()
if 'email_col' in df.columns:
    df['email_col'] = df['email_col'].str.lower()

if 'price_col' in df.columns:
    df['price_col'] = df['price_col'].astype(str).str.replace(r'[$,]', '', regex=True)
    df['price_col'] = pd.to_numeric(df['price_col'], errors='coerce')

if 'date_col' in df.columns:
    df['date_col'] = pd.to_datetime(df['date_col'], errors='coerce')

if 'category_col' in df.columns:
    df['category_col'] = df['category_col'].astype('category')

critical_cols = ['id_col', 'date_col']
existing_critical = [c for c in critical_cols if c in df.columns]
if existing_critical:
    df = df.dropna(subset=existing_critical).copy()

if 'notes_col' in df.columns:
    df['notes_missing_flag'] = df['notes_col'].isnull().astype(int)

num_cols = df.select_dtypes(include=[np.number]).columns
if 'notes_missing_flag' in num_cols:
    num_cols = num_cols.drop('notes_missing_flag')

for col in num_cols:
    if df[col].isnull().sum() > 0:
        df[col] = df[col].fillna(df[col].median())

cat_cols = df.select_dtypes(include=['category', 'object', 'string']).columns
for col in cat_cols:
    if col == 'notes_col':
        continue
    if df[col].isnull().sum() > 0:
        mode_series = df[col].mode()
        if not mode_series.empty:
            df[col] = df[col].fillna(mode_series.iloc[0])

for col in num_cols:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    df[col] = np.clip(df[col], lower_bound, upper_bound)

after_rows = len(df)
after_missing = df.isnull().sum().sum()
after_duplicates = df.duplicated().sum()

summary = pd.DataFrame({
    'Metric': ['Rows', 'Missing values', 'Duplicates'],
    'Before': [before_rows, before_missing, before_duplicates],
    'After': [after_rows, after_missing, after_duplicates]
})

print(summary.to_string(index=False))
print(f"\nRows {before_rows} -> {after_rows} | Missing values {before_missing} -> {after_missing} | Duplicates {before_duplicates} -> {after_duplicates}")

df.to_csv('clean_data.csv', index=False)
print(df)