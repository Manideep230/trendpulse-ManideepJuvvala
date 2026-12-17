# TrendPulse · Hacker News analysis

A four-stage Python pipeline for exploring which topics reach the Hacker News front page and how story scores relate to comment counts. It saves intermediate datasets so you can rerun the charts without collecting stories again.

## Reproduce the analysis

Run from the repository root in a Python virtual environment.

```sh
python -m pip install requests urllib3 pandas numpy matplotlib
python task1_data_collection.py
```

The [collector](task1_data_collection.py) reads the Hacker News top stories feed, assigns categories using title keywords and writes a dated JSON file under `data/`. The current collector disables certificate verification. Review that setting before live use.

**Filename to check** — The [processing script](task2_data_processing.py) expects `data/trends_20260414.json`. If your snapshot has a different date, make a copy with the expected filename in a clean working directory. Keep the original so you know when the data was collected.

```sh
python task2_data_processing.py
python task3_analysis.py
python task4_visualization.py
```

| Output | What to look for |
| --- | --- |
| `data/trends_clean.csv` | Deduplicated records with required fields present |
| `data/trends_analysed.csv` | Input for the [charts](task4_visualization.py) |
| `outputs/dashboard.png` | Top stories, topic distribution and score versus comments |

The [analysis](task3_analysis.py) also prints summary statistics and the most commented story. Each snapshot represents one collection time. Keyword counts depend on the category list and can miss stories with ambiguous titles.
