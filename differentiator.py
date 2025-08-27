import pandas as pd
from tabulate import tabulate
from different_rows import different_rows

dfs = []
for i in range(3):
    dfs.append(pd.read_csv(f'./o{i}.csv'))

for df in dfs:
    df['Name']= df['Name'].str.title()
    df['Designation'] = df['Name'].str.title()
    df['Address'] = df['Address'].str.title()

ds = (different_rows(dfs))

df = dfs[-1]
df['different_columns']=None

for i in ds['different_indices']:
    df.loc[i,'different_columns']=str(ds.loc[i,'different_columns'])

print(tabulate(ds))
df.to_csv('./output_final.csv')
