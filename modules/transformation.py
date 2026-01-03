from sklearn.preprocessing import StandardScaler

def scale_population(df, columns):
    """
    Scale population columns to standard range
    (mean=0, std=1)
    """
    scaler = StandardScaler()
    df[columns] = scaler.fit_transform(df[columns])
    print(f"Scaled columns: {columns}")
    return df
