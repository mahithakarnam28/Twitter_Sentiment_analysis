"""
main.py
-------
Entry point for the Twitter Sentiment Analysis Simulator.
Runs the full pipeline: generate data -> analyze sentiment -> visualize results.

Usage:
    python main.py
"""

import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from data_generator import generate_dataset
from sentiment_analysis import analyze_dataframe
from visualize import generate_all_charts


def main():
    os.makedirs("data", exist_ok=True)
    os.makedirs("output", exist_ok=True)

    print("Step 1/3: Generating simulated Twitter dataset...")
    df = generate_dataset(n=500, out_path="data/simulated_tweets.csv")

    print("\nStep 2/3: Running sentiment analysis (TextBlob)...")
    analyzed_df = analyze_dataframe(df)
    analyzed_df.to_csv("output/analyzed_tweets.csv", index=False)
    print("Saved -> output/analyzed_tweets.csv")

    print("\nSentiment breakdown:")
    print(analyzed_df["sentiment"].value_counts())

    print("\nStep 3/3: Generating visual reports...")
    generate_all_charts(analyzed_df)

    print("\nDone! Check the 'output/' folder for charts and analyzed_tweets.csv")


if __name__ == "__main__":
    main()
