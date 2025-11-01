# -----------------------------
# DATA ANALYSIS & VISUALIZATION
# -----------------------------

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Load the CSV File
df = pd.read_csv("data.csv")

print("✅ Data Loaded Successfully!\n")
print("First 5 Rows:\n", df.head())
print("\nDataset Shape:", df.shape)
print("\nDataset Info:")
print(df.info())
print("\nSummary Statistics:\n", df.describe())

# Step 2: Calculate Average of a Column
if 'Sales' in df.columns:
    average_sales = df['Sales'].mean()
    print("\n📊 Average Sales:", round(average_sales, 2))
else:
    print("\n⚠️ Column 'Sales' not found in dataset.")

# Step 3: Bar Chart - Average Sales by Region
if 'Region' in df.columns and 'Sales' in df.columns:
    region_sales = df.groupby('Region')['Sales'].mean()
    region_sales.plot(kind='bar', color='skyblue', edgecolor='black')
    plt.title('Average Sales by Region')
    plt.xlabel('Region')
    plt.ylabel('Average Sales')
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.show()
else:
    print("\n⚠️ Columns 'Region' or 'Sales' missing for bar chart.")

# Step 4: Scatter Plot - Sales vs Profit
if 'Sales' in df.columns and 'Profit' in df.columns:
    plt.figure(figsize=(6, 4))
    plt.scatter(df['Sales'], df['Profit'], alpha=0.6, color='teal')
    plt.title('Sales vs Profit')
    plt.xlabel('Sales')
    plt.ylabel('Profit')
    plt.tight_layout()
    plt.show()
else:
    print("\n⚠️ Columns 'Sales' or 'Profit' missing for scatter plot.")

# Step 5: Correlation Heatmap
plt.figure(figsize=(8, 5))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap='coolwarm', linewidths=0.5)
plt.title('Correlation Heatmap')
plt.tight_layout()
plt.show()

# Step 6: Insights & Observations
print("\n📈 Insights & Observations:")
print("""
1️⃣ The 'Sales' column has an average value showing the overall performance.
2️⃣ The 'Region' with the highest average sales indicates better market presence.
3️⃣ A positive relationship between 'Sales' and 'Profit' shows that increasing sales generally boosts profits.
4️⃣ Negative correlation with 'Discount' suggests over-discounting might hurt profits.
5️⃣ Outliers in scatter plots can indicate problem areas (like returns or low-profit deals).
""")
