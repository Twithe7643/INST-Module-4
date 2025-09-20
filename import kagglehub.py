import kagglehub
import pandas as pd
import seaborn as sns
import os
import matplotlib.pyplot as plt

# Download dataset
path = kagglehub.dataset_download("sujaykapadnis/horror-movies-profits-dataset")

print("Path to dataset files:", path)
print("Files inside:", os.listdir(path))

# Automatically find the first CSV in the folder
csv_files = [f for f in os.listdir(path) if f.endswith(".csv")]
print("CSV files found:", csv_files)

# Load the first one
csv_path = os.path.join(path, csv_files[0])
horror_movie_df = pd.read_csv(csv_path)


horror_movie_df["Profit"] = horror_movie_df["worldwide_gross"] - horror_movie_df["production_budget"].astype(int)
horror_movie_df["release_date"] = pd.to_datetime(horror_movie_df["release_date"], errors="coerce")
avg_profit_genre = horror_movie_df.groupby("genre")["Profit"].mean().sort_values(ascending=False).reset_index()

# Extract the year
horror_movie_df["year"] = horror_movie_df["release_date"].dt.year
horror_movie_df["decade"] = (horror_movie_df["year"] // 10) * 10



sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (10,6)

# -------------------------------
# 4. Histogram of profits
# -------------------------------
sns.histplot(horror_movie_df["Profit"], bins=30, kde=True, color="crimson")
plt.title("Distribution of Horror Movie Profits", fontsize=16)
plt.xlabel("Profit ($)", fontsize=12)
plt.ylabel("Number of Movies", fontsize=12)
plt.show()

sns.barplot(x="Profit", y="genre", data=avg_profit_genre, palette="viridis")
plt.title("Average Profit by Genre", fontsize=16)
plt.xlabel("Average Profit ($)", fontsize=12)
plt.ylabel("Genre", fontsize=12)
plt.show()