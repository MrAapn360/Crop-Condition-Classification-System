import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
data = pd.read_csv("crop_conditions.csv")

# Display first 5 rows
print("FIRST 5 ROWS:")
print(data.head())

# Display dataset shape
print("\nDATASET SHAPE:")
print(data.shape)

# Display column names
print("\nCOLUMN NAMES:")
print(data.columns.tolist())

# Display information about dataset
print("\nDATASET INFORMATION:")
data.info()

# Display statistical summary
print("\nSTATISTICAL SUMMARY:")
print(data.describe())

# Check missing values
print("\nMISSING VALUES:")
print(data.isnull().sum())

# Total missing values
print("\nTOTAL MISSING VALUES:")
print(data.isnull().sum().sum())

# Check duplicate records
print("\nDUPLICATE ROWS:")
print(data.duplicated().sum())

# Count each crop condition
print("\nCROP CONDITION DISTRIBUTION:")
print(data["crop_condition"].value_counts())

# Calculate percentages
print("\nCROP CONDITION PERCENTAGES:")
print(data["crop_condition"].value_counts(normalize=True) * 100)


# Plotting
# plt.figure(figsize=(8, 5))

# sns.countplot(
#     data=data,
#     x="crop_condition",
#     hue="crop_condition",
#     order=["Healthy", "Moderate", "At Risk"],
#     palette="Set2",
#     legend=False
# )

# plt.title("Crop Condition Distribution")
# plt.xlabel("Crop Condition")
# plt.ylabel("Number of Records")

# plt.tight_layout()
# plt.show()


# Distribution of Numerical Features
# numeric_columns = data.select_dtypes(
#     include=np.number
# ).columns

# data[numeric_columns].hist(
#     figsize=(15, 12),
#     bins=20,
#     edgecolor="black"
# )

# plt.suptitle("Distribution of Agricultural Features")
# plt.tight_layout()
# plt.show()


# Correlation Heatmap
# plt.figure(figsize=(12, 8))

# correlation = data.select_dtypes(
#     include=np.number
# ).corr()

# sns.heatmap(
#     correlation,
#     annot=True,
#     cmap="coolwarm",
#     fmt=".2f"
# )

# plt.title("Correlation Heatmap")

# plt.tight_layout()
# plt.show()

# Crop Type vs Crop Condition
# plt.figure(figsize=(10, 5))

# sns.countplot(
#     data=data,
#     x="crop_type",
#     hue="crop_condition",
#     palette="Set2"
# )

# plt.title("Crop Type vs Crop Condition")
# plt.xlabel("Crop Type")
# plt.ylabel("Number of Records")

# plt.tight_layout()
# plt.show()
