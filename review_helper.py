from textblob import TextBlob
from collections import Counter
import pandas as pd
import emoji
from wordcloud import WordCloud
import matplotlib.pyplot as plt


# ================= SENTIMENT =================
def sentiment_analysis(df):
    df['polarity'] = df['comment'].apply(
        lambda x: TextBlob(x).sentiment.polarity
    )

    df['sentiment'] = df['polarity'].apply(
        lambda p: 'Positive' if p > 0.1 else 'Negative' if p < -0.1 else 'Neutral'
    )
    return df


def sentiment_summary(df):
    total = len(df)
    counts = df['sentiment'].value_counts()

    return {
        "total_reviews": total,
        "positive": counts.get('Positive', 0),
        "negative": counts.get('Negative', 0),
        "neutral": counts.get('Neutral', 0),
        "positive_pct": round(counts.get('Positive', 0) * 100 / total, 2),
        "negative_pct": round(counts.get('Negative', 0) * 100 / total, 2),
        "neutral_pct": round(counts.get('Neutral', 0) * 100 / total, 2)
    }


# ================= BUSINESS DECISION =================
def business_decision(summary):
    if summary['positive_pct'] >= 70:
        return "✅ Product is performing VERY WELL. Continue strategy."
    elif summary['negative_pct'] >= 40:
        return "🚨 Product has SERIOUS ISSUES. Immediate improvement required."
    else:
        return "⚠️ Mixed feedback. Optimize weak areas."


# ================= WORD ANALYSIS =================
def extract_keywords(df, sentiment_type):
    words = []
    for msg in df[df['sentiment'] == sentiment_type]['comment']:
        for w in msg.lower().split():
            if len(w) > 3:
                words.append(w)

    return pd.DataFrame(
        Counter(words).most_common(15),
        columns=['word', 'count']
    )


# ================= EMOJI =================
def emoji_analysis(df):
    emojis = [ch for msg in df['comment'] for ch in msg if ch in emoji.EMOJI_DATA]
    return pd.DataFrame(Counter(emojis).most_common(), columns=['emoji', 'count'])


# ================= WORD CLOUD =================
def generate_wordcloud(df, sentiment):
    text = " ".join(df[df['sentiment'] == sentiment]['comment'])
    wc = WordCloud(width=600, height=400, background_color="white")
    return wc.generate(text)