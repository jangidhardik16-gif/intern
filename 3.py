import pandas as pd

df = pd.read_csv('sales.csv')
print(df.head())

df.fillna(df.select_dtypes('number').median(), inplace=True)
df.fillna('Unknown', inplace=True)
df.drop_duplicates(inplace=True)

df['Revenue'] = df['Quantity'] * df['Price']

print("Total Revenue:", df['Revenue'].sum())

print(df.groupby('Product')['Revenue'].sum())

print(df.groupby('Customer')['Revenue'].sum())

print(df.groupby('Category')['Revenue'].sum())

df['OrderDate'] = pd.to_datetime(df['OrderDate'])

print(df.groupby(df['OrderDate'].dt.month)['Revenue'].sum())