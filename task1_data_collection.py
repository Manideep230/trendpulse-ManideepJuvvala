# task1_data_collection.py
# Fetch trending HackerNews stories

import datetime
import json
import time
import os
import requests
import urllib3.exceptions

# Disable SSL warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Request header
headers = {"User-Agent": "TrendPulse/1.0"}

# Get top story IDs
resp = requests.get('https://hacker-news.firebaseio.com/v0/topstories.json', headers=headers, verify=False)
top_stories_ids = resp.json()

# Category keywords
categories = {
    'technology':    ["AI", "software", "tech", "code", "computer", "data", "cloud", "API", "GPU", "LLM"],
    'worldnews':     ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    'sports':        ["NFL", "NBA", "FIFA", "sport", "game", "team", "player", "league", "championship"],
    'science':       ["research", "study", "space", "physics", "biology", "discovery", "NASA", "genome"],
    'entertainment': ["movie", "film", "music", "Netflix", "game", "book", "show", "award", "streaming"]
}

# Store results
records = []

# Fetch each story
for id in top_stories_ids:
    try:
        resp_ = requests.get(
            url=f'https://hacker-news.firebaseio.com/v0/item/{id}.json',
            headers=headers,
            verify=False
        )
    except requests.exceptions.RequestException as e:
        print(f"Request failed for story {id}: {e}")
        continue

    # Check response
    if resp_.status_code == 200:
        story_details = resp_.json()
    else:
        print(f"Failed to fetch story {id}: {resp_.status_code}")
        continue

    # Match category
    for category, keywords in categories.items():
        title = story_details['title'].lower()

        if any(keyword.lower() in title for keyword in keywords):
            records.append({
                'post_id': id,
                'title': story_details.get('title'),
                'category': category,
                'score': story_details.get('score'),
                'num_comments': story_details.get('descendants'),
                'author': story_details.get('by'),
                'collected_at': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })

    # Delay request
    time.sleep(2)

# Create folder
os.makedirs('data', exist_ok=True)

# Save file
date_str = datetime.datetime.now().strftime("%Y%m%d")
file_path = f'data/trends_{date_str}.json'

with open(file_path, 'w') as f:
    json.dump(records, f, indent=2)

# Print result
print(f"Collected {len(records)} stories. Saved to {file_path}")
