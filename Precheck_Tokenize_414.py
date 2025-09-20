import string
from nltk.tokenize import TweetTokenizer
from collections import Counter

# 1. File path variable (change this to your test file path)
input_file = r"C:\Users\Twith\OneDrive\414INST Work\test01_cc_sharealike.txt"


# 2. Read file content
with open(input_file, "r", encoding="utf-8") as f:
    text = f.read()

word_tokenizer = TweetTokenizer() 

tokens = word_tokenizer.tokenize(text) #Splits words from TweetTokinzer

# Convert to lowercase and skip punctuation
clean_token = [] #Open List
for token in tokens: 
    token_lower = token.lower() #Turns words from file into lowercase
    if token_lower not in string.punctuation: 
        clean_token.append(token_lower) #Confirms lowercase words are not punctuation Adds lowercase words to open list


freq = Counter(clean_token) #Counts frequency

for word, count in freq.most_common(): #Prints results
    print(word, count, sep="\t")
