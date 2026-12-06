
"""
ISM2411 Lab 13 — First DataFrame — Retail Sales Explorer
Name: Kaden

SELF-ASSESSMENT

1. A boolean filter checks rows to see if they meet a condition.
   It only keeps the rows that match what you are looking for.

2. df["revenue"] selects one column as a Series.
   df[["revenue"]] selects the column as a DataFrame.
   This matters when working with data that needs to stay in
   DataFrame format.

3. Pandas is useful because it can quickly organize, filter,
   calculate, and analyze large amounts of data.
"""

# Exercise 1: Load the data
import pandas as pd

df = pd.read_csv('data/retail_sales.csv')

print("EXERCISE 1")
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)


# Exercise 2: Filter by region
print("\nEXERCISE 2")

south = df[df['region'] == 'South']

print(len(south))
print(south.head())


# Exercise 3: Top 5 by revenue
print("\nEXERCISE 3")

top_five = df.sort_values('revenue', ascending=False).head(5)

print(top_five)


# Exercise 4: Two-condition filter
print("\nEXERCISE 4")

big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]

print(len(big_south))
print(big_south.head())


# Exercise 5: A new column
print("\nEXERCISE 5")

df['per_unit'] = df['revenue'] / df['quantity']

print(df.head())
print(df['per_unit'].mean())


# Exercise 6: Unique values
print("\nEXERCISE 6")

print(df['region'].unique())
print(df['region'].value_counts())


# Exercise 7: Select columns
print("\nEXERCISE 7")

selected = df[['region', 'product', 'revenue']]

print(selected.shape)


# Exercise 8: Save
print("\nEXERCISE 8")

df.to_csv('data/explored.csv', index=False)

print("File saved successfully!")
