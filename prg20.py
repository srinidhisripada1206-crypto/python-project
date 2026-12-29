import pandas as pd
import matplotlib.pyplot as plt

# Series and DataFrame
s = pd.Series([10, 20, 30])
df = pd.DataFrame({
    'Name': ['A', 'B', 'C'],
    'Marks': [80, 90, None],
    'Age': [20, 21, 22]
})

print("Series:\n", s)
print("\nDataFrame:\n", df)

# Single-level indexing
print("\nIndexing:", df.loc[0, 'Name'])

# Hierarchical indexing
df2 = df.set_index(['Name', 'Age'])
print("\nHierarchical Index:\n", df2)

# Missing data
df['Marks'] = df['Marks'].fillna(df['Marks'].mean())

# Arithmetic and Boolean operations
df['Total'] = df['Marks'] + 10
print("\nMarks > 80:\n", df[df['Marks'] > 80])

# Aggregation
print("\nAverage:", df['Marks'].mean())

# Merge
d1 = pd.DataFrame({'Name': ['A', 'B'], 'City': ['Hyd', 'Delhi']})
merged = pd.merge(df, d1, on='Name')
print("\nMerged:\n", merged)

# Write and read file
df.to_csv('students.csv', index=False)
data = pd.read_csv('students.csv')
print("\nFile Data:\n", data)

# Plot columns and table
df.plot(x='Name', y='Marks', kind='bar')
plt.show()