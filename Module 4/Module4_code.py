import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score

#Reads data
netflix_df = pd.read_csv(r"C:\Users\Twith\OneDrive\414INST Work\module 4\Netflix subscription fee Dec-2021.csv", sep= ",")
print(netflix_df)
print(netflix_df.columns)

#Numeric Columns 
netflix_features = [
    "Total Library Size",
    "No. of TV Shows",
    "No. of Movies",
    "Cost Per Month - Basic ($)",
    "Cost Per Month - Standard ($)",
    "Cost Per Month - Premium ($)"
]

#Dataframe for Numeric columns
netflix_feature_Df = netflix_df[netflix_features].copy()
netflix_feature_Df

scaler = StandardScaler()
X_scaled = scaler.fit_transform(netflix_feature_Df)

#Fits and predicts data within specified range
sil_score = []
k_range = range(2,10)
for k in k_range:
    kmeans = KMeans(n_clusters=k, random_state=42)
    labels = kmeans.fit_predict(X_scaled)
    sil_score.append(silhouette_score(X_scaled, labels))

best_index = sil_score.index(max(sil_score))
best_k = list(k_range)[best_index]

#Runs model
final_model = KMeans(n_clusters=best_k, random_state=42)
netflix_df['Cluster'] = final_model.fit_predict(X_scaled)

#Summary of cluster averages
cluster_summary = netflix_df.groupby('Cluster')[netflix_features].mean()
print(cluster_summary)

#List of every country in cluster
cluster_countries = netflix_df.groupby('Cluster')['Country'].apply(list)
for cluster, countries in cluster_countries.items():
    print(f"\nCluster {cluster} countries ({len(countries)} total): {countries}")

#Final Cluster Summary
cluster_summary = netflix_df.groupby('Cluster')[netflix_features].mean()
print("\nCluster summary (averages including all subscription tiers):")
print(cluster_summary)




