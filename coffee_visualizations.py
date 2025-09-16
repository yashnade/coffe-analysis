# ===============================
# Coffee, Sleep & Health Dataset
# Visualization with Seaborn & Matplotlib
# ===============================

# 1. Imports
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# for consistent style
sns.set(style="whitegrid", palette="Set2")

# ===============================
# 2. Load Dataset
# ===============================
# Replace with your dataset file name
df = pd.read_csv("synthetic_coffee_health_10000.csv")

# Check first rows
print(df.head())

# ===============================
# 3. Basic Info
# ===============================
print("\nDataset shape:", df.shape)
print("\nMissing values:\n", df.isnull().sum())
print("\nSummary stats:\n", df.describe(include="all"))

# ===============================
# 4. Visualization Section
# ===============================

# (A) Gender Distribution
plt.figure(figsize=(6,4))
sns.countplot(data=df, x="Gender")
plt.title("Gender Distribution")
plt.tight_layout()
plt.show()

# (B) Coffee Intake by Gender
plt.figure(figsize=(7,5))
sns.boxplot(data=df, x="Gender", y="Coffee_Intake")
plt.title("Coffee Intake by Gender")
plt.tight_layout()
plt.show()

# (C) Sleep Hours vs Sleep Quality
plt.figure(figsize=(7,5))
sns.violinplot(data=df, x="Sleep_Quality", y="Sleep_Hours", inner="quart")
plt.title("Sleep Hours by Sleep Quality")
plt.tight_layout()
plt.show()

# (D) Coffee Intake vs Sleep Hours
plt.figure(figsize=(7,5))
sns.scatterplot(data=df, x="Coffee_Intake", y="Sleep_Hours", hue="Gender", alpha=0.7)
plt.title("Coffee Intake vs Sleep Hours")
plt.tight_layout()
plt.show()

# (E) Stress Level by Occupation
plt.figure(figsize=(9,5))
sns.countplot(data=df, x="Occupation", hue="Stress_Level")
plt.title("Stress Level by Occupation")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()

# (F) Heart Rate Distribution by Stress Level
plt.figure(figsize=(7,5))
sns.boxplot(data=df, x="Stress_Level", y="Heart_Rate", palette="Set3")
plt.title("Heart Rate Distribution by Stress Level")
plt.tight_layout()
plt.show()

# (G) Physical Activity Hours vs BMI
plt.figure(figsize=(7,5))
sns.scatterplot(data=df, x="Physical_Activity_Hours", y="BMI", hue="Gender")
plt.title("Physical Activity vs BMI")
plt.tight_layout()
plt.show()

# (H) Smoking & Alcohol Habits
plt.figure(figsize=(6,4))
sns.countplot(data=df, x="Smoking", hue="Alcohol_Consumption")
plt.title("Smoking vs Alcohol Consumption")
plt.xticks([0,1], ["Non-Smoker","Smoker"])
plt.legend(title="Alcohol", labels=["No","Yes"])
plt.tight_layout()
plt.show()

# (I) Correlation Heatmap (numerical columns)
plt.figure(figsize=(10,7))
num_cols = df.select_dtypes(include=[np.number])
sns.heatmap(num_cols.corr(), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap (Numeric Features)")
plt.tight_layout()
plt.show()

# ===============================
# 5. Insights (write-up after plots)
# ===============================
# Example insights you can add to README.md:
# - Higher coffee intake appears linked with fewer sleep hours.
# - Stress levels vary significantly across occupations (Healthcare & Office jobs show higher stress).
# - Physical activity is inversely related to BMI (more exercise, healthier BMI range).
# - Smokers often overlap with alcohol consumers in the dataset.
# - Females generally consume slightly less coffee than males but have better sleep quality distribution.
