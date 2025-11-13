import pandas as pd

df = pd.read_csv('customer_sales.csv')
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.to_period('M')
monthly_totals = df.groupby('Month')['TotalSale'].sum()
print('Monthly totals:\n', monthly_totals)
