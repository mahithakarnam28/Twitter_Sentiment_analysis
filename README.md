# Twitter Sentiment Analysis Simulator

A Python project that simulates social media sentiment analysis. Since live
Twitter/X API access now requires a paid developer tier, this project
generates a realistic **simulated tweet dataset** (varied topics, usernames,
timestamps, engagement metrics) and runs a full sentiment analysis + reporting
pipeline on top of it — the same techniques you'd apply to real scraped data.

## What it does
1. **Generates data** — creates ~500 simulated tweets across 12 topics
   (tech, movies, food, sports, politics, etc.) using positive/negative/neutral
   templates, so the dataset has realistic variety.
2. **Cleans & analyzes text** — strips URLs, mentions, and symbols, then scores
   each tweet's polarity and subjectivity using **TextBlob** (NLP).
3. **Classifies sentiment** — Positive / Negative / Neutral based on polarity.
4. **Visualizes results** — generates 4 charts with **Matplotlib**:
   - Sentiment distribution (bar chart)
   - Sentiment share (pie chart)
   - Average polarity per topic (horizontal bar chart)
   - Sentiment trend over time (line chart)

## Project structure
```
twitter-sentiment-analysis/
├── main.py                     # Runs the full pipeline
├── requirements.txt
├── src/
│   ├── data_generator.py       # Simulated tweet dataset generator
│   ├── sentiment_analysis.py   # Text cleaning + TextBlob sentiment scoring
│   └── visualize.py            # Matplotlib chart generation
├── data/
│   └── simulated_tweets.csv    # Generated dataset (created on run)
└── output/
    ├── analyzed_tweets.csv     # Tweets + polarity/subjectivity/sentiment
    ├── sentiment_distribution.png
    ├── sentiment_pie.png
    ├── topic_avg_polarity.png
    └── sentiment_trend.png
```




