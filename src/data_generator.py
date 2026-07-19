"""
data_generator.py
------------------
Generates a simulated Twitter-style dataset since live Twitter/X API
access requires paid developer keys. Tweets are built from realistic
templates across multiple topics (tech, movies, food, sports, politics)
so the sentiment pipeline has varied, semi-noisy real-world-like text.
"""

import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

TOPICS = ["iPhone launch", "new Marvel movie", "local pizza place",
          "cricket match", "election debate", "new AI model",
          "traffic in the city", "weather today", "college exams",
          "cricket world cup", "electric cars", "online classes"]

POSITIVE_TEMPLATES = [
    "I absolutely love the {topic}, it's amazing! 😍",
    "The {topic} exceeded my expectations, so happy right now.",
    "Best {topic} experience ever, highly recommend to everyone!",
    "Can't stop smiling because of the {topic}, incredible stuff.",
    "{topic} was fantastic, great job by everyone involved!",
    "Honestly the {topic} made my whole week, love it.",
]

NEGATIVE_TEMPLATES = [
    "I really hate how the {topic} turned out, so disappointing.",
    "The {topic} was a complete waste of time, terrible experience.",
    "Worst {topic} ever, I'm so frustrated right now.",
    "Not happy at all with the {topic}, expected way better.",
    "{topic} was awful, please do better next time.",
    "This {topic} is a disaster, extremely annoyed.",
]

NEUTRAL_TEMPLATES = [
    "The {topic} happened today, not sure how I feel about it.",
    "Just saw an update about the {topic}, will share more later.",
    "{topic} is trending right now on social media.",
    "Here is some information about the {topic} for anyone interested.",
    "The {topic} is scheduled for tomorrow according to reports.",
    "People are talking about the {topic}, mixed reactions so far.",
]

USERNAMES = [f"user_{i}" for i in range(1, 201)]


def generate_tweet():
    topic = random.choice(TOPICS)
    label_choice = random.choice(["pos", "neg", "neu"])
    if label_choice == "pos":
        template = random.choice(POSITIVE_TEMPLATES)
    elif label_choice == "neg":
        template = random.choice(NEGATIVE_TEMPLATES)
    else:
        template = random.choice(NEUTRAL_TEMPLATES)
    text = template.format(topic=topic)
    return text, topic


def generate_dataset(n=500, out_path="data/simulated_tweets.csv"):
    rows = []
    start_date = datetime(2026, 1, 1)
    for i in range(n):
        text, topic = generate_tweet()
        tweet_id = 100000 + i
        username = random.choice(USERNAMES)
        timestamp = start_date + timedelta(minutes=random.randint(0, 200000))
        likes = random.randint(0, 500)
        retweets = random.randint(0, 200)
        rows.append({
            "tweet_id": tweet_id,
            "username": username,
            "timestamp": timestamp.strftime("%Y-%m-%d %H:%M:%S"),
            "topic": topic,
            "text": text,
            "likes": likes,
            "retweets": retweets,
        })

    df = pd.DataFrame(rows)
    df.to_csv(out_path, index=False)
    print(f"Generated {n} simulated tweets -> {out_path}")
    return df


if __name__ == "__main__":
    generate_dataset()
