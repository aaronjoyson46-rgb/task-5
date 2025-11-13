import pandas as pd

df = pd.read_csv('customer_sales.csv')
df['Product_lower'] = df['ProductName'].str.lower()
df['Code'] = df['ProductName'].str[:3].str.upper()
print(df[['ProductName','Product_lower','Code']].head())
