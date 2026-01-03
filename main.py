from modules.data_import import load_data, export_data
from modules.data_cleaning import clean_data
from modules.stats_analysis import descriptive_statistics
from modules.visualization import basic_visualization, advanced_visualization
from modules.modeling import (
    create_population_category,
    knn_classification,
    kmeans_clustering
)

DATA_PATH = r"data\tn_population.xlsx"
OUTPUT_PATH = r"data\cleaned_tn_population.xlsx"

df = load_data(DATA_PATH)

df.columns = [col.replace('\n', ' ').strip() for col in df.columns]

df = clean_data(df)

export_data(df, OUTPUT_PATH)

descriptive_statistics(df)

basic_visualization(df)
advanced_visualization(df)

df = create_population_category(df)
knn_classification(df)

kmeans_clustering(df)
