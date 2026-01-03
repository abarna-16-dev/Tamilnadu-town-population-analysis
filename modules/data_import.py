import pandas as pd

def load_data(file_path):
    df = pd.read_excel(file_path, engine="openpyxl")

    with pd.option_context('display.max_rows', None, 'display.max_columns', None):
        print("All Records")
        
    print("\nDataset Info:")
    print(df.info())

    print("\nMissing Values Per Column:")
    print(df.isna().sum())

    return df

def export_data(df, output_path):
    df.to_excel(output_path, index=False)
    print(f"Cleaned data exported to: {output_path}")
