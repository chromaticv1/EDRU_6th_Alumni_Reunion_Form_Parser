import pandas as pd

# def different_rows(df_A: pd.DataFrame, df_B: pd.DataFrame) -> pd.DataFrame:
#     # Align indexes and columns (intersection)
#     common_index = df_A.index.intersection(df_B.index)
#     common_cols = df_A.columns.intersection(df_B.columns)
#
#     a = df_A.loc[common_index, common_cols]
#     b = df_B.loc[common_index, common_cols]
#
#     # Treat NaN==NaN as equal; remove sentinel if you prefer NaN vs NaN as different
#     sentinel = object()
#     a_filled = a.fillna(sentinel)
#     b_filled = b.fillna(sentinel)
#
#     diff_bool = a_filled != b_filled  # DataFrame of booleans
#
#     rows_with_diff = []
#     for idx, row in diff_bool.iterrows():
#         diff_cols = row.index[row].tolist()
#         if diff_cols:  # keep only rows with at least one difference
#             rows_with_diff.append((idx, diff_cols))
#
#     if rows_with_diff:
#         df_C = pd.DataFrame(rows_with_diff, columns=['different_indices', 'different_columns'])
#     else:
#         df_C = pd.DataFrame(columns=['different_indices', 'different_columns'])
#
#     return df_C


import pandas as pd
from typing import List

def different_rows(dfs: List[pd.DataFrame]) -> pd.DataFrame:
    """
    Compare a list of DataFrames and return rows where any value differs.
    Returns a DataFrame with columns:
      - different_indices: the original index value (keeps index dtype)
      - different_columns: list of column names that differ among the DataFrames

    Notes:
    - Only compares the intersection of indexes and intersection of columns across all DataFrames.
    - Treats NaN == NaN as equal.
    - Omits rows that are identical across all DataFrames.
    """
    if not dfs:
        return pd.DataFrame(columns=['different_indices', 'different_columns'])

    # Compute common index and columns across all DataFrames
    common_index = dfs[0].index
    common_cols = dfs[0].columns
    for df in dfs[1:]:
        common_index = common_index.intersection(df.index)
        common_cols = common_cols.intersection(df.columns)

    if len(common_index) == 0 or len(common_cols) == 0:
        return pd.DataFrame(columns=['different_indices', 'different_columns'])

    # Subset and align all DataFrames to common index/columns
    aligned = [df.loc[common_index, common_cols] for df in dfs]

    # Fill NaNs with a sentinel so NaN == NaN
    sentinel = object()
    filled = [df.fillna(sentinel) for df in aligned]

    rows = []
    for idx in common_index:
        diff_cols = []
        for col in common_cols:
            # collect values from each dataframe for this cell
            vals = tuple(df.at[idx, col] for df in filled)
            # if not all values are identical, mark column as different
            if not all(v == vals[0] for v in vals[1:]):
                diff_cols.append(col)
        if diff_cols:
            rows.append((idx, diff_cols))

    if rows:
        return pd.DataFrame(rows, columns=['different_indices', 'different_columns'])
    else:
        return pd.DataFrame(columns=['different_indices', 'different_columns'])
