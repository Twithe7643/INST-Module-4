import kagglehub
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

# -------------------------------
# 1. Download dataset
# -------------------------------
path = kagglehub.dataset_download("sujaykapadnis/horror-movies-dataset")

# Find the CSV file in the folder
csv_file = [f for f in os.listdir(path) if f.endswith(".csv")][0]
csv_path = os.path.join(path, csv_file)

# Load CSV into pandas
df = pd.read_csv(csv_path)

# -------------------------------
# 2. Filter released movies with revenue > 0
# -------------------------------
horror_df = df[(df["status"] == "Released") & (df["revenue"] > 0)]

# -------------------------------
# 3. Create Profit column
# -------------------------------
horror_df["Profit"] = (horror_df["revenue"] - horror_df["budget"]).astype(int)

# -------------------------------
# 4. Most popular sub-genres
# -------------------------------
# Split genre names if multiple genres
horror_df["genre_list"] = horror_df["genre_names"].str.split(", ")
horror_genres = horror_df.explode("genre_list")

# Average popularity by sub-genre
avg_popularity = horror_genres.groupby("genre_list")["popularity"].mean().sort_values(ascending=False).reset_index()

# Plot
sns.set_style("whitegrid")
plt.figure(figsize=(10,6))
sns.barplot(
    x="popularity",
    y="genre_list",
    data=avg_popularity,
    color="skyblue"
)
plt.title("Average Popularity by Horror Sub-Genre", fontsize=16)
plt.xlabel("Average Popularity", fontsize=12)
plt.ylabel("Sub-Genre", fontsize=12)
plt.show()

# -------------------------------
# 5. Top 10 most popular horror movies
# -------------------------------
top_popular = horror_df.sort_values("popularity", ascending=False).head(10)

# Print table of top 10 movies with profit
print("Top 10 Most Popular Horror Movies with Profit:")
print(top_popular[["original_title", "popularity", "Profit"]])

# Plot top 10 movies
plt.figure(figsize=(10,6))
sns.barplot(
    x="popularity",
    y="original_title",
    data=top_popular,
    color="salmon"
)
plt.title("Top 10 Most Popular Horror Movies", fontsize=16)
plt.xlabel("Popularity", fontsize=12)
plt.ylabel("Movie Title", fontsize=12)
plt.show()
