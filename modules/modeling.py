import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.cluster import KMeans
from sklearn.metrics import accuracy_score

def create_population_category(df):
    """
    Categorize towns based on 2011 population:
    Low, Medium, High
    """
    df["Population_Category"] = pd.qcut(
        df["Population Census 2011-03-01"],
        q=3,
        labels=["Low", "Medium", "High"]
    )
    print("\nPopulation categories added (Low, Medium, High).")
    return df


def knn_classification(df):
    """
    Predict population category using previous census data
    """
    X = df[[
        "Population Census 1991-03-01",
        "Population Census 2001-03-01",
        "Population Census 2011-03-01"
    ]]
    y = df["Population_Category"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = KNeighborsClassifier(n_neighbors=5)
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)

    print(f"k-NN Prediction Accuracy: {accuracy*100:.2f}%")
    return accuracy


def kmeans_clustering(df):
    """
    Group towns into 3 clusters based on 2001 & 2011 population
    """
    X = df[["Population Census 2001-03-01", "Population Census 2011-03-01"]]

    kmeans = KMeans(n_clusters=3, random_state=42)
    clusters = kmeans.fit_predict(X)

    plt.figure(figsize=(8,5))
    plt.scatter(X.iloc[:,0], X.iloc[:,1], c=clusters, cmap='viridis')
    plt.xlabel("Population in 2001")
    plt.ylabel("Population in 2011")
    plt.title("Towns Grouped by Population (k-Means Clustering)")
    plt.show()

    print("k-Means clustering completed (3 groups).")
    return clusters
