import pandas as pd

df = pd.read_csv('customer_sales.csv')
pivot = df.pivot_table(values='TotalSale', index='Region', columns='ProductName', aggfunc='sum', fill_value=0)
print(pivot)
