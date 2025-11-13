import pandas as pd

df = pd.read_csv('customer_sales.csv')
filtered = df.loc[(df['CustomerType']=='Retail') & (df['Region']=='South') & (df['TotalSale']>1000)]
print(filtered.head())
