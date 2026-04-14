import os
import pandas as pd

# Load data
df = pd.read_json('data/trends_20260414.json')
print(f"Loaded {df.shape[0]} stories from file")

# Remove duplicates
df.drop_duplicates(subset='post_id', inplace=True)
print(f"After removing duplicates: {df.shape[0]}")

# Remove missing values
df.dropna(subset=['post_id', 'title', 'score'], inplace=True)
print(f"After removing nulls: {df.shape[0]}")

# Convert to integers
df[['score', 'num_comments']] = df[['score', 'num_comments']].astype(int)

# Remove low scores
df = df[df['score'] >= 5]
print(f"After removing low scores: {df.shape[0]}")

# Clean title text
df['title'] = df['title'].astype(str).str.strip()

# Save CSV
os.makedirs('data', exist_ok=True)
df.to_csv('data/trends_clean.csv', index=False)

print(f"Saved {df.shape[0]} rows to data/trends_clean.csv")

# Show category counts
print(df.groupby('category').size().to_string())
