import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt



# Load the CSV
horror_df = pd.read_csv(r"C:\Users\Twith\OneDrive\414INST Work\horror_movies.csv")


horror_df_clean = horror_df[(horror_df['status'] == 'Released') & (horror_df['revenue'] > 0)].copy() # Keep only released movies with revenue > 0
horror_df_clean['budget'] = horror_df_clean['budget'].astype(int) # Convert budget to integers
horror_df_clean['revenue'] = horror_df_clean['revenue'].astype(int) # Converts revenue to integers
horror_df_clean['Profit'] = horror_df_clean['revenue'] - horror_df_clean['budget'] #Creates profit 
top_votes = horror_df_clean.sort_values('vote_count', ascending=False).head(10) #Sorts by top votes


plt.figure(figsize=(10,6)) #Plot for top votes
sns.barplot(
    data=top_votes,
    x='vote_count',
    y='original_title',
    palette='magma'
)
plt.title('Top 10 Most Voted Horror Movies')
plt.xlabel('Number of Votes')
plt.ylabel('Movie Title')
plt.show()


most_popular_horror = horror_df_clean.sort_values('popularity', ascending=False).head(10) #Sorts by popularity

plt.figure(figsize=(10,6)) #Plot for popularity
sns.barplot(
    data=most_popular_horror,
    x='popularity',
    y='original_title',
    palette='viridis'
)
plt.title('Top 10 Most Popular Horror Movies')
plt.xlabel('Popularity Score')
plt.ylabel('Movie Title')
plt.show()

most_profitable_horror = horror_df_clean.sort_values('Profit', ascending=False).head(10) #Sorts by most profitable
most_profitable_horror['Profit_Millions'] = most_profitable_horror['Profit'] / 1_000_000 #Makes X axis easier to understand for profit

plt.figure(figsize=(10,6)) #Plot for profit
sns.barplot(
    data=most_profitable_horror,
    x='Profit_Millions',   
    y='original_title',
    palette='coolwarm'
)
plt.title('Top 10 Most Profitable Horror Movies')
plt.xlabel('Profit (Millions $)')
plt.ylabel('Movie Title')
plt.show()
