import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

def basic_visualization(df):

    plt.figure(figsize=(8,5))
    df["Population Census 2011-03-01"].plot(kind='hist', bins=20)
    plt.title("Population Distribution (2011)")
    plt.xlabel("Population")
    plt.ylabel("Number of Towns")
    plt.show()


    top_districts = df["District"].value_counts().head(10)
    plt.figure(figsize=(8,5))
    top_districts.plot(kind='bar', color='skyblue')
    plt.title("Top 10 Districts by Number of Towns")
    plt.xlabel("District")
    plt.ylabel("Number of Towns")
    plt.show()


def advanced_visualization(df):
    """
    More detailed plots (optional)
    """
    numeric_df = df.select_dtypes(include='number')


    sns.pairplot(numeric_df)
    plt.show()


    plt.figure(figsize=(8,6))
    sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm")
    plt.title("Population Correlation Heatmap")
    plt.show()


    plt.figure(figsize=(8,5))
    sns.violinplot(data=numeric_df)
    plt.title("Population Distribution (Violin Plot)")
    plt.show()
