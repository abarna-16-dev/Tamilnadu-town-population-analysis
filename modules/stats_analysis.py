import pandas as pd

def descriptive_statistics(df):
    """
    Show simple & readable statistics:
    Mean, Median, Min, Max, Variance, Missing Values
    """
    numeric_df = df.select_dtypes(include='number')
    stats = numeric_df.describe().T
    stats['median'] = numeric_df.median()
    stats['variance'] = numeric_df.var()
    stats['missing'] = numeric_df.isna().sum()
    stats = stats.round(2)

    print("\nDescriptive Statistics (Easy to Read):")
    print(stats)
    return stats
