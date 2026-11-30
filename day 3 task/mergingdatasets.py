import pandas as pd
customers_data = [
    (101, 'Arun', 'Chennai'),
    (102, 'Priya', 'Mumbai'),
    (103, 'Rahul', 'Chennai'),
    (105, 'Divya', 'Bangalore')
]
pd.DataFrame(customers_data, columns=['customer_id', 'name', 'city']).to_csv('customers.csv', index=False)
customers = pd.read_csv('customers.csv')
orders_data = [
    (1, 101, 500),
    (2, 102, 1200),
    (3, 103, 750),
    (4, 101, 300),
    (5, 104, 900)
]
orders = pd.DataFrame(orders_data, columns=['order_id', 'customer_id', 'amount'])
inner_merged = pd.merge(orders, customers, on='customer_id', how='inner')
print(f"Inner join rows: {len(inner_merged)} (customer 104 dropped)")
print(inner_merged, "\n")
left_merged = pd.merge(customers, orders, on='customer_id', how='left')
no_orders = left_merged[left_merged['order_id'].isna()]['name'].tolist()
print(f"No orders: {', '.join(no_orders)}\n")
outer_merged = pd.merge(customers, orders, on='customer_id', how='outer')
unmatched_order = outer_merged[outer_merged['name'].isna()]['customer_id'].tolist()
print(f"Order without customer: customer_id {', '.join(map(str, unmatched_order))}")

