import pandas as pd

# Create a dataset
data = {
    'Age': [20, 25, None, 30, 35],
    'Salary': [20000, 25000, 30000, None, 40000],
    'Gender': ['Male', 'Female', 'Male', None, 'Female']
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Handle missing numerical values (mean strategy)
df[['Age', 'Salary']] = df[['Age', 'Salary']].fillna(df[['Age', 'Salary']].mean())

# Handle missing categorical values (most frequent / mode strategy)
df['Gender'] = df['Gender'].fillna(df['Gender'].mode()[0])

print("\nAfter Handling Missing Values:")
print(df)

# Encode categorical data (alphabetical order like LabelEncoder: Female=0, Male=1)
df['Gender'] = df['Gender'].astype('category').cat.codes

print("\nAfter Encoding:")
print(df)

# Perform feature scaling (StandardScaler formula: (x - mean) / std)
num_cols = ['Age', 'Salary']
df[num_cols] = (df[num_cols] - df[num_cols].mean()) / df[num_cols].std(ddof=0)

print("\nAfter Feature Scaling:")
print(df.round(2))
