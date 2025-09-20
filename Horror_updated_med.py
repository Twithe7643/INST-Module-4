import kagglehub
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

# -------------------------------
# 1. Download dataset using kagglehub
# -------------------------------
path = kagglehub.dataset_download("sujaykapadnis/horror-movies-dataset")
print("Path to dataset files:", path)

# Find the CSV file in the folder
csv_file = [f for f in os.listdir(path) if f.endswith(".csv")][0]
csv_path = os.path.join(path, csv_file)

# Load CSV into pandas
df = pd.read_csv(csv_path)


# -------------------------------
# 1. Load the dataset
# -------------------------------
df = pd.read_csv("horror_movies.csv")  # replace with your path

# -------------------------------
# 2. Filter only released movies with revenue > 0
# -------------------------------
horror_df = df[(df["status"] == "Released") & (df["revenue"] > 0)]

# -------------------------------
# 3. Create Profit column (integer)
# -------------------------------
horror_df["Profit"] = (horror_df["revenue"] - horror_df["budget"]).astype(int)

# -------------------------------
# 4. Visualization settings
# -------------------------------
sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (10,6)

# -------------------------------
# 5. Histogram of profits
# -------------------------------
sns.histplot(horror_df["Profit"], bins=30, kde=True, color="crimson")
plt.title("Distribution of Horror Movie Profits", fontsize=16)
plt.xlabel("Profit ($)", fontsize=12)
plt.ylabel("Number of Movies", fontsize=12)
plt.show()

# -------------------------------
# 6. Top 10 most profitable horror movies
# -------------------------------
top10 = horror_df.sort_values("Profit", ascending=False).head(10)
sns.barplot(
    x="Profit",
    y="original_title",
    data=top10,
    hue="original_title",
    palette="coolwarm",
    dodge=False,
    legend=False
)
plt.title("Top 10 Most Profitable Horror Movies", fontsize=16)
plt.xlabel("Profit ($)", fontsize=12)
plt.ylabel("Movie Title", fontsize=12)
plt.show()

# -------------------------------
# 7. Average profit by sub-genre
# -------------------------------
# Split genre_names by comma, then explode
horror_df["genre_names_list"] = horror_df["genre_names"].str.split(", ")
horror_genres = horror_df.explode("genre_names_list")

avg_profit_genre = horror_genres.groupby("genre_names_list")["Profit"].mean().sort_values(ascending=False).reset_index()

sns.barplot(
    x="Profit",
    y="genre_names_list",
    data=avg_profit_genre,
    hue="genre_names_list",
    palette="viridis",
    dodge=False,
    legend=False
)
plt.title("Average Profit by Horror Sub-Genre", fontsize=16)
plt.xlabel("Average Profit ($)", fontsize=12)
plt.ylabel("Sub-Genre", fontsize=12)
plt.show()
