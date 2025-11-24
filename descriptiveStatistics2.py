import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -------------------------------------------------------------
# Load data

df = pd.read_csv("data.csv")

# -------------------------------------------------------------
# Columns to fix for index 2

columns_to_fix = [
    "Weight", "Gender", "Hobby", "City",
    "Education", "MaritalStatus", "Number of children"
]

# -------------------------------------------------------------
for col in columns_to_fix:
    if pd.api.types.is_numeric_dtype(df[col]):
        df.loc[2, col] = df[col].median()  
    else:
        if df[col].mode().size > 0:
            df.loc[2, col] = df[col].mode()[0]

# -------------------------------------------------------------
#  Replace Hobby == "Esfahan" with  its next record

idx = df.index[df["Hobby"] == "Esfahan"]
for i in idx:
    if i + 1 < len(df):
        df.loc[i, "Hobby"] = df.loc[i + 1, "Hobby"]

# -------------------------------------------------------------
#  General data cleaning: fill NaN values and remove duplicates

numeric_cols = df.select_dtypes(include=[np.number]).columns
categorical_cols = df.select_dtypes(exclude=[np.number]).columns

for col in numeric_cols:
    df[col] = df[col].fillna(df[col].mean())

for col in categorical_cols:
    if df[col].mode().size > 0:
        df[col] = df[col].fillna(df[col].mode()[0])

df = df.drop_duplicates()

# -------------------------------------------------------------
# Save cleaned file

df_clean_path = "data_cleaned.csv"
df.to_csv(df_clean_path, index=False)
print("Cleaned file saved as:", df_clean_path)

# -------------------------------------------------------------
# Add person names

df["Person"] = [f"Person {i+1}" for i in range(len(df))]

# -------------------------------------------------------------
# Income columns

income_cols = [
    'January income','February income','March income','April income','May income',
    'June income','July income','August income','September income',
    'October income','November income','December income'
]

# -------------------------------------------------------------
# Compute average income

df["AverageIncome"] = df[income_cols].mean(axis=1)

# -------------------------------------------------------------
# Bar chart for average income

plt.figure(figsize=(12,6))
plt.bar(df["Person"], df["AverageIncome"])
plt.title("Average Annual Income per Person")
plt.xlabel("Person")
plt.ylabel("Average Income")
plt.xticks(rotation=65)
plt.tight_layout()
plt.show()

# -------------------------------------------------------------
# Line chart for monthly trend

plt.figure(figsize=(14,6))

for i in range(len(df)):
    plt.plot(income_cols, df.loc[i, income_cols], marker="o", label=df["Person"][i])

plt.title("Monthly Income Trend per Person")
plt.xlabel("Month")
plt.ylabel("Income")
plt.xticks(rotation=65)
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
