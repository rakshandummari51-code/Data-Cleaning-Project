import pandas as pd

df = pd.read_csv('../data/raw_data.csv')

# Remove duplicates
df = df.drop_duplicates()

# Fill missing values
df['Age'] = df['Age'].fillna(df['Age'].mean())
df['Salary'] = df['Salary'].fillna(df['Salary'].median())

# Remove invalid emails
df = df[df['Email'].str.contains('@')]

print(df)

# Save cleaned data
df.to_csv('../data/cleaned_data.csv', index=False)

print("Cleaning completed!")