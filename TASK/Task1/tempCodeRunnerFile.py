import pandas as pd

# Load your dataset
df = pd.read_excel("dataSet.xlsx")
df.to_csv('output_file.csv', index=False)