import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Read data from CSV file
df = pd.read_csv("country_vaccinations.csv")

# Display first 10 rows
print(df.head(10))

# Check for any null values in each column
print(df.isnull().any())

# Visualize missing values using a heatmap (optimize by using a subset of data)
# Note: The comment says 100 rows, but the code says :5200
subset = df.iloc[:5200, :] 
plt.figure(figsize=(12, 8))
sns.heatmap(subset.isnull(), cbar=False, cmap="viridis")
plt.show()

# Display first 10 rows again
print(df.head(10))

# Drop rows where all values are NaN
# Note: To save changes, use df = df.dropna(how="all") or inplace=True
df.dropna(how="all")

# Fill missing values using backward fill method
# Note: To save changes, use df = df.fillna(method="bfill")
df.fillna(method="bfill")

# Interpolate missing values
# Note: To save changes, use df = df.interpolate()
df.interpolate()
# Display first 10 rows again
print(df.head(10))

# Check for any null values in each column again
print(df.isnull().any())

# Visualize missing values again using something other than a heatmap (e.g., bar plot)
missing_values = df.isnull().sum()
plt.figure(figsize=(12, 8))
missing_values.plot(kind="bar")
plt.title("Missing Values in Each Column")
plt.xlabel("Columns")
plt.ylabel("Number of Missing Values")
plt.xticks(rotation=45)
plt.show()
