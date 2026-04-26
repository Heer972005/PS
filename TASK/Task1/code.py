import pandas as pd
import matplotlib.pyplot as plt
# Load your dataset
df = pd.read_excel("dataSet.xlsx")
df.to_csv('output_file.csv', index=False)


df = df[df['Budget_Cleaned'] < 500000000]
X = df['Budget_Cleaned'].iloc[0:100] / 1e6 
Y = df['Rating'].iloc[0:100]

n = len(X)

sum_X = X.sum()
sum_Y = Y.sum()
sum_X2 = (X**2).sum()
sum_XY = (X * Y).sum()

# Apply Least Squares Formula
b = (n * sum_XY - sum_X * sum_Y) / (n * sum_X2 - (sum_X ** 2))
a = (sum_Y - b * sum_X) / n

print("n =", n)
print("ΣX =", sum_X)
print("ΣY =", sum_Y)
print("ΣX² =", sum_X2)
print("ΣXY =", sum_XY)

print("\nSlope (b) =", b)
print("Intercept (a) =", a)

print("\nRegression Equation:")
print(f"Y = {a} + {b}X")


Y_pred = a + b * X

plt.scatter(X, Y)
plt.plot(X, Y_pred)
plt.xlabel("Budget")
plt.ylabel("Rating")
plt.title("Least Squares Regression")
plt.show()