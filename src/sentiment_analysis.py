"""
sentiment_analysis.py
----------------------
Preprocesses tweet text and scores each tweet using TextBlob's
polarity score. Classifies each tweet into Positive, Negative, or
Neutral based on the polarity threshold.
"""

import re
import pandas as pd
from textblob import TextBlob


def clean_text(text):
    """Basic tweet preprocessing: remove URLs, mentions, hashtags symbols, extra spaces."""
    text = re.sub(r"http\S+|www\S+", "", text)          # remove URLs
    text = re.sub(r"@\w+", "", text)                     # remove @mentions
    text = re.sub(r"#", "", text)                         # keep hashtag word, drop symbol
    text = re.sub(r"[^A-Za-z0-9\s.,!?']", "", text)      # remove emojis/special chars
    text = re.sub(r"\s+", " ", text).strip()
    return text


def get_sentiment(text):
    """Returns (polarity, subjectivity, label) for a piece of text."""
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity

    if polarity > 0.1:
        label = "Positive"
    elif polarity < -0.1:
        label = "Negative"
    else:
        label = "Neutral"

    return polarity, subjectivity, label


def analyze_dataframe(df):
    """Applies cleaning + sentiment scoring to an entire tweet DataFrame."""
    df = df.copy()
    df["clean_text"] = df["text"].apply(clean_text)

    results = df["clean_text"].apply(get_sentiment)
    df["polarity"] = results.apply(lambda x: x[0])
    df["subjectivity"] = results.apply(lambda x: x[1])
    df["sentiment"] = results.apply(lambda x: x[2])

    return df


if __name__ == "__main__":
    df = pd.read_csv("data/simulated_tweets.csv")
    analyzed = analyze_dataframe(df)
    analyzed.to_csv("output/analyzed_tweets.csv", index=False)
    print(analyzed[["text", "sentiment", "polarity"]].head(10))
    print("\nSentiment counts:")
    print(analyzed["sentiment"].value_counts())
