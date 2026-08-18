"""
CodeAlpha Data Analytics Internship - Task 4: Sentiment Analysis
----------------------------------------------------------------------
Classifies each book's description as Positive, Negative, or Neutral
using a lexicon-based approach: count how many words in the text match
a curated list of positive/negative opinion words, and score accordingly.

This is a lightweight, dependency-free version of the technique behind
tools like VADER/TextBlob - useful when you want to see exactly how
the scoring works rather than treat it as a black box.
"""

import re
import pandas as pd

# A compact opinion lexicon. In a larger project you'd swap this for a
# published lexicon (e.g. Bing Liu's Opinion Lexicon, or VADER's word list).
POSITIVE_WORDS = {
    "love", "loves", "loved", "lovely", "best", "beautiful", "brilliant",
    "wonderful", "amazing", "great", "good", "happy", "haunting", "genius",
    "delight", "delightful", "fun", "funny", "humorous", "hope", "hopeful",
    "inspiring", "inspire", "triumph", "success", "successful", "adventure",
    "magic", "magical", "celebrate", "celebrates", "laugh", "smile", "joy",
    "joyful", "unforgettable", "addictive", "compelling", "vivid", "warm",
    "gentle", "kind", "peace", "peaceful", "wise", "wisdom", "extraordinary",
    "classic", "masterpiece", "charming", "witty", "clever", "captivating",
}

NEGATIVE_WORDS = {
    "murder", "murders", "death", "dead", "dying", "kill", "killed",
    "killing", "war", "horror", "haunted", "fear", "afraid", "scared",
    "tragedy", "tragic", "sad", "grief", "pain", "painful", "cruel",
    "violence", "violent", "brutal", "dark", "darkness", "evil", "hate",
    "hatred", "wicked", "nasty", "harmful", "victim", "victims", "crime",
    "criminal", "abuse", "abandoned", "lonely", "loneliness", "broken",
    "betrayal", "betray", "revenge", "danger", "dangerous", "terror",
    "nightmare", "worry", "worried", "collapse", "struggle", "suffering",
    "demons", "psychopath", "disaster",
}


def clean_and_tokenize(text):
    text = text.lower()
    words = re.findall(r"[a-z']+", text)
    return words


def score_sentiment(text):
    if not isinstance(text, str) or not text.strip():
        return 0, 0, 0.0, "Neutral"

    words = clean_and_tokenize(text)
    pos_hits = sum(1 for w in words if w in POSITIVE_WORDS)
    neg_hits = sum(1 for w in words if w in NEGATIVE_WORDS)

    total_opinion_words = pos_hits + neg_hits
    if total_opinion_words == 0:
        polarity = 0.0
    else:
        polarity = (pos_hits - neg_hits) / total_opinion_words

    if polarity > 0.15:
        label = "Positive"
    elif polarity < -0.15:
        label = "Negative"
    else:
        label = "Neutral"

    return pos_hits, neg_hits, round(polarity, 3), label


def analyze_dataframe(df, text_col="description"):
    results = df[text_col].apply(score_sentiment)
    df["positive_words"] = results.apply(lambda r: r[0])
    df["negative_words"] = results.apply(lambda r: r[1])
    df["polarity"] = results.apply(lambda r: r[2])
    df["sentiment"] = results.apply(lambda r: r[3])
    return df


if __name__ == "__main__":
    df = pd.read_csv("../data/books_dataset.csv")
    df = analyze_dataframe(df)

    print("=" * 70)
    print("SENTIMENT ANALYSIS OF BOOK DESCRIPTIONS")
    print("=" * 70)
    for _, row in df.iterrows():
        print(f"\n'{row['title']}'  ->  {row['sentiment']}  (polarity: {row['polarity']})")
        print(f"   positive words found: {row['positive_words']}, negative words found: {row['negative_words']}")

    print("\n" + "=" * 70)
    print("SUMMARY")
    print("=" * 70)
    print(df["sentiment"].value_counts())

    df.to_csv("../outputs/sentiment_results.csv", index=False)
    print("\nSaved detailed results to ../outputs/sentiment_results.csv")
