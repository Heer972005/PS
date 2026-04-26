import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv(r"G:\sem4\PS\TASK\Ttutorial 1 G1  A batch _Wholesale_customers_data.csv")

# Basic Info
print(df.info())
print(df.describe())

df.groupby("Channel")[["Fresh","Milk","Grocery","Frozen","Detergents_Paper","Delicassen"]].mean().plot(kind="bar")
plt.title("Channel-wise Average Spending")
plt.ylabel("Amount")
plt.show()

df.groupby("Region")[["Fresh","Milk","Grocery","Frozen","Detergents_Paper","Delicassen"]].mean().plot(kind="bar")
plt.title("Region-wise Average Spending")
plt.ylabel("Amount")
plt.show()


print("\nRegion-wise mean:\n", df.groupby("Region").mean())
print("\nChannel-wise mean:\n", df.groupby("Channel").mean())

#outliers
cols = ["Fresh","Milk","Grocery","Frozen","Detergents_Paper","Delicassen"]

for col in cols:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = df[(df[col] < lower) | (df[col] > upper)]

    print(f"{col}:")
    print("Lower Bound:", lower)
    print("Upper Bound:", upper)
    print("Number of Outliers:", len(outliers))
    print()

#standard deviation
print("\nStandard Deviation:\n", df[["Fresh","Milk","Grocery","Frozen","Detergents_Paper","Delicassen"]].std())

#boxplot
sns.boxplot(data=df[["Fresh","Milk","Grocery","Frozen","Detergents_Paper","Delicassen"]])
plt.title("Item Distribution")
plt.show()
