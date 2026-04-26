import pandas as pd
import numpy as np
from tabulate import tabulate

df=pd.read_excel(r"Tutorial 2  G1 A batch_MU_Students.xlsx")
print(df.columns)

ct_major = pd.crosstab(df['Gender'], df['Major'])
print(tabulate(ct_major, headers='keys', tablefmt='pretty'))