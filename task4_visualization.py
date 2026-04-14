import pandas as pd
import os
import matplotlib.pyplot as plt

# Create output folder
os.makedirs('outputs', exist_ok=True)

# Load data
df = pd.read_csv('data/trends_analysed.csv', encoding='latin-1')

# Chart 1: Top 10 by score
top10 = df.nlargest(10, 'score').sort_values('score')

# Shorten long titles
titles = top10['title'].apply(lambda x: x[:47] + '...' if len(str(x)) > 50 else x)

plt.figure(figsize=(12, 6))
plt.barh(titles, top10['score'])
plt.xlabel('Score')
plt.ylabel('Story Title')
plt.title('Top 10 Stories by Score')
plt.tight_layout()
plt.savefig('outputs/chart1_top_stories.png')
plt.show()
plt.close()

# Chart 2: Stories per category
cat_counts = df['category'].value_counts().to_dict()
x = list(cat_counts.keys())
y = list(cat_counts.values())

plt.figure(figsize=(12, 6))
plt.bar(x, y)
plt.xlabel('Categories')
plt.ylabel('Number of Stories')
plt.title('Stories per Category')
plt.savefig('outputs/chart2_categories.png')
plt.show()

# Chart 3: Score vs comments
df['is_popular'] = df['score'] >= df['score'].median()

pop = df[df['is_popular']]
non_pop = df[~df['is_popular']]

plt.figure(figsize=(10, 6))
plt.scatter(non_pop['score'], non_pop['num_comments'], alpha=0.5, label='Not Popular')
plt.scatter(pop['score'], pop['num_comments'], alpha=0.5, label='Popular')
plt.xlabel('Score')
plt.ylabel('Number of Comments')
plt.title('Score vs Comments')
plt.legend()
plt.tight_layout()
plt.savefig('outputs/chart3_scatter.png')
plt.show()
plt.close()

# Dashboard (all charts)
fig, axes = plt.subplots(2, 2, figsize=(18, 12))
fig.suptitle('TrendPulse Dashboard')

# Chart 1
axes[0, 0].barh(titles, top10['score'])
axes[0, 0].set_title('Top Stories')

# Chart 2
axes[0, 1].bar(x, y)
axes[0, 1].set_title('Categories')

# Chart 3
axes[1, 0].scatter(non_pop['score'], non_pop['num_comments'], alpha=0.5)
axes[1, 0].scatter(pop['score'], pop['num_comments'], alpha=0.5)
axes[1, 0].set_title('Score vs Comments')

# Empty space
axes[1, 1].axis('off')

plt.tight_layout()
plt.savefig('outputs/dashboard.png')
plt.show()
plt.close()
