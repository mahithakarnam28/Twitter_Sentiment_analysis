"""
visualize.py
------------
Generates visual reports from the analyzed sentiment data:
1. Overall sentiment distribution (bar chart)
2. Sentiment share (pie chart)
3. Average polarity per topic (bar chart)
4. Sentiment trend over time (line chart)
"""

import pandas as pd
import matplotlib.pyplot as plt

COLORS = {"Positive": "#2ecc71", "Negative": "#e74c3c", "Neutral": "#95a5a6"}


def plot_sentiment_distribution(df, out_path="output/sentiment_distribution.png"):
    counts = df["sentiment"].value_counts().reindex(["Positive", "Neutral", "Negative"])
    plt.figure(figsize=(6, 4))
    plt.bar(counts.index, counts.values, color=[COLORS[c] for c in counts.index])
    plt.title("Tweet Sentiment Distribution")
    plt.xlabel("Sentiment")
    plt.ylabel("Number of Tweets")
    for i, v in enumerate(counts.values):
        plt.text(i, v + 2, str(v), ha="center")
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()
    print(f"Saved -> {out_path}")


def plot_sentiment_pie(df, out_path="output/sentiment_pie.png"):
    counts = df["sentiment"].value_counts().reindex(["Positive", "Neutral", "Negative"])
    plt.figure(figsize=(5, 5))
    plt.pie(counts.values, labels=counts.index, autopct="%1.1f%%",
            colors=[COLORS[c] for c in counts.index], startangle=90)
    plt.title("Sentiment Share")
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()
    print(f"Saved -> {out_path}")


def plot_topic_sentiment(df, out_path="output/topic_avg_polarity.png"):
    topic_avg = df.groupby("topic")["polarity"].mean().sort_values()
    plt.figure(figsize=(8, 5))
    colors = ["#e74c3c" if v < 0 else "#2ecc71" for v in topic_avg.values]
    plt.barh(topic_avg.index, topic_avg.values, color=colors)
    plt.title("Average Sentiment Polarity by Topic")
    plt.xlabel("Average Polarity")
    plt.axvline(0, color="black", linewidth=0.8)
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()
    print(f"Saved -> {out_path}")


def plot_sentiment_trend(df, out_path="output/sentiment_trend.png"):
    df = df.copy()
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df["date"] = df["timestamp"].dt.date
    trend = df.groupby(["date", "sentiment"]).size().unstack(fill_value=0)
    trend = trend.reindex(columns=["Positive", "Neutral", "Negative"], fill_value=0)

    plt.figure(figsize=(9, 5))
    for sentiment in trend.columns:
        plt.plot(trend.index, trend[sentiment], label=sentiment,
                  color=COLORS[sentiment], marker="o", markersize=3)
    plt.title("Sentiment Trend Over Time")
    plt.xlabel("Date")
    plt.ylabel("Number of Tweets")
    plt.legend()
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()
    print(f"Saved -> {out_path}")


def generate_all_charts(df):
    plot_sentiment_distribution(df)
    plot_sentiment_pie(df)
    plot_topic_sentiment(df)
    plot_sentiment_trend(df)


if __name__ == "__main__":
    df = pd.read_csv("output/analyzed_tweets.csv")
    generate_all_charts(df)
