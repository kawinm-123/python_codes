import pandas as pd

data = {
    'order_id': ['1', '2', '3', '4', '5', '6'],
    'customer_id':[101,102,101,101,103,104],
    'amount': [500, None, 700, 700, 300, 900]
}

df = pd.DataFrame(data)
df.to_csv('orders.csv', index=False)

df = pd.read_csv('orders.csv')

print("Missing:", df.isna().sum().sum())
print("Duplicates:", df.duplicated().sum())

df = df.drop_duplicates()

median_val = df['amount'].median()
df['amount'] = df['amount'].fillna(median_val)
df['amount'] = pd.to_numeric(df['amount'])
df['order_id'] = df['order_id'].astype(str)

print("Median used:", median_val)

result = df.groupby('customer_id').agg(
    total=('amount', 'sum'),
    orders=('order_id', 'count')
)

print(result)
