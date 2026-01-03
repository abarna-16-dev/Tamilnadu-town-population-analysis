import pandas as pd
import numpy as np

def clean_data(df):
    df.columns = [col.replace('\n', ' ').strip() for col in df.columns]

    df.replace('...', np.nan, inplace=True)

    pop_columns = [ 
        "Population Census 1991-03-01",
        "Population Census 2001-03-01",
        "Population Census 2011-03-01"
    ]

    for col in pop_columns:
        df[col] = df[col].astype(str).str.replace(',', '')
        df[col] = pd.to_numeric(df[col], errors='coerce')

    df[pop_columns] = df[pop_columns].fillna(df[pop_columns].mean())

    df.drop_duplicates(inplace=True)

    return df
