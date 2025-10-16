import pandas as pd
#Load the data
# Load metadata.csv (adjust path if needed)
metadata = pd.read_csv("metadata.csv/metadata.csv", low_memory=False)

# Examine first few rows
print(metadata.head())

# Check structure and column types
print(metadata.info())

# Check dimensions
print("Rows, Columns:", metadata.shape)

#Basic exploration
# Check missing values
important_cols = ['title', 'abstract', 'publish_time', 'authors', 'doi', 'journal']
print(metadata[important_cols].isnull().sum())

# Summary of numerical columns
print(metadata.describe())

#Handle missing data
# Drop columns with >50% missing
missing_percent = metadata.isnull().mean() * 100
cols_to_drop = missing_percent[missing_percent > 50].index
metadata_cleaned = metadata.drop(columns=cols_to_drop)

# Drop rows missing essential info
important_cols = ['title', 'abstract', 'publish_time']
metadata_cleaned = metadata_cleaned.dropna(subset=important_cols)

# Fill less critical missing values
metadata_cleaned['authors'] = metadata_cleaned['authors'].fillna("Unknown")
metadata_cleaned['journal'] = metadata_cleaned['journal'].fillna("Unknown")

#Prepare data for analysis
# Convert publish_time to datetime
metadata_cleaned['publish_time'] = pd.to_datetime(metadata_cleaned['publish_time'], errors='coerce')

# Extract year
metadata_cleaned['year'] = metadata_cleaned['publish_time'].dt.year

# Create new columns, e.g., abstract word count
metadata_cleaned['abstract_word_count'] = metadata_cleaned['abstract'].apply(lambda x: len(str(x).split()))

#Basic analysis
# Count papers by year
papers_by_year = metadata_cleaned['year'].value_counts().sort_index()
print(papers_by_year)

# Top journals
top_journals = metadata_cleaned['journal'].value_counts().head(10)
print(top_journals)

# Most frequent words in titles
from collections import Counter
import re

all_titles = " ".join(metadata_cleaned['title'].dropna().tolist())
words = re.findall(r'\w+', all_titles.lower())
top_words = Counter(words).most_common(20)
print(top_words)




