import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns

# WhatsApp modules
import preprocessor
import helper

# Review modules
import review_preprocessor
import review_helper

st.set_page_config("Multi Text Analyzer", layout="wide")
st.title("📊 Multi Text Analyzer")

# ================= SIDEBAR =================
st.sidebar.title("🔍 Select Analysis Type")

analysis_type = st.sidebar.radio(
    "Choose Analysis",
    ["WhatsApp Chat Analysis", "Comment / Review Analysis"]
)

uploaded_file = st.sidebar.file_uploader("Upload File")

# =====================================================
# ================= WHATSAPP CHAT =====================
# =====================================================
if analysis_type == "WhatsApp Chat Analysis" and uploaded_file:

    data = uploaded_file.getvalue().decode("utf-8")
    df = preprocessor.preprocess(data)

    st.sidebar.subheader("User Selection")
    user_list = sorted(df['user'].unique().tolist())
    if 'group_notification' in user_list:
        user_list.remove('group_notification')
    user_list.insert(0, "Overall")

    selected_user = st.sidebar.selectbox("Select User", user_list)

    if st.sidebar.button("Analyze 🚀"):

        # ===== Stats =====
        st.subheader("📌 Key Statistics")
        c1, c2, c3, c4 = st.columns(4)
        stats = helper.fetch_stats(selected_user, df)

        c1.metric("Messages", stats[0])
        c2.metric("Words", stats[1])
        c3.metric("Media", stats[2])
        c4.metric("Links", stats[3])

        # ===== Monthly Timeline =====
        st.subheader("📅 Monthly Timeline")
        timeline = helper.monthly_timeline(selected_user, df)
        fig, ax = plt.subplots()
        ax.plot(timeline['time'], timeline['message'], marker='o')
        plt.xticks(rotation=45)
        st.pyplot(fig)

        # ===== Daily Timeline =====
        st.subheader("🗓️ Daily Timeline")
        daily = helper.daily_timeline(selected_user, df)
        fig, ax = plt.subplots()
        ax.plot(daily['only_date'], daily['message'])
        plt.xticks(rotation=45)
        st.pyplot(fig)

        # ===== Activity Map =====
        st.subheader("🔥 Activity Map")
        c1, c2 = st.columns(2)

        with c1:
            busy_day = helper.week_activity_map(selected_user, df)
            fig, ax = plt.subplots()
            ax.bar(busy_day.index, busy_day.values)
            plt.xticks(rotation=45)
            st.pyplot(fig)

        with c2:
            busy_month = helper.month_activity_map(selected_user, df)
            fig, ax = plt.subplots()
            ax.bar(busy_month.index, busy_month.values)
            plt.xticks(rotation=45)
            st.pyplot(fig)

        # ===== Heatmap =====
        st.subheader("🧊 Weekly Heatmap")
        heatmap = helper.activity_heatmap(selected_user, df)
        fig, ax = plt.subplots(figsize=(10, 5))
        sns.heatmap(heatmap, cmap="YlGnBu", ax=ax)
        st.pyplot(fig)

        # ===== Busy Users =====
        if selected_user == "Overall":
            st.subheader("👥 Most Active Users")
            x, user_df = helper.most_busy_users(df)
            st.bar_chart(x)
            st.dataframe(user_df)

        # ===== WordCloud =====
        st.subheader("☁️ Word Cloud")
        wc = helper.create_wordcloud(selected_user, df)
        fig, ax = plt.subplots()
        ax.imshow(wc)
        ax.axis("off")
        st.pyplot(fig)

        # ===== Common Words =====
        st.subheader("📝 Common Words")
        common = helper.most_common_words(selected_user, df)
        st.bar_chart(common.set_index('word'))

        # ===== Emoji Analysis =====
        st.subheader("😄 Emoji Analysis")
        emoji_df = helper.emoji_helper(selected_user, df)
        st.dataframe(emoji_df.head(10))

        # ===== Crime Analysis =====
        st.subheader("🚨 Crime & Illegal Activity Analysis")
        crime_df = helper.crime_word_analysis(selected_user, df)

        if crime_df.empty:
            st.success("✅ No crime-related words detected.")
        else:
            st.error(f"⚠️ {len(crime_df)} crime-related messages found")
            st.dataframe(crime_df)

# =====================================================
# =============== COMMENT / REVIEW ====================
# =====================================================
elif analysis_type == "Comment / Review Analysis" and uploaded_file:

    df = review_preprocessor.preprocess_reviews(uploaded_file)

    st.subheader("📌 Review Dataset Preview")
    st.dataframe(df.head())

    if st.sidebar.button("Analyze 🚀"):

        # ===== Sentiment Analysis =====
        df = review_helper.sentiment_analysis(df)
        summary = review_helper.sentiment_summary(df)

        st.subheader("📊 Sentiment Overview")
        c1, c2, c3 = st.columns(3)
        c1.metric("👍 Positive", summary["positive"])
        c2.metric("👎 Negative", summary["negative"])
        c3.metric("😐 Neutral", summary["neutral"])

        # ===== Sentiment Pie =====
        st.subheader("🥧 Sentiment Distribution")
        fig, ax = plt.subplots()
        ax.pie(
            [summary["positive"], summary["negative"], summary["neutral"]],
            labels=["Positive", "Negative", "Neutral"],
            autopct="%1.1f%%",
            startangle=90
        )
        st.pyplot(fig)

        # ===== Business Decision =====
        st.subheader("📈 Business Recommendation")
        decision = review_helper.business_decision(summary)
        st.success(decision)

        # ===== Keyword Analysis =====
        st.subheader("🔑 Top Positive Keywords")
        pos_words = review_helper.extract_keywords(df, "Positive")
        st.dataframe(pos_words)

        st.subheader("⚠️ Top Negative Keywords")
        neg_words = review_helper.extract_keywords(df, "Negative")
        st.dataframe(neg_words)

        # ===== WordCloud =====
        st.subheader("☁️ Positive Review WordCloud")
        wc = review_helper.generate_wordcloud(df, "Positive")
        fig, ax = plt.subplots()
        ax.imshow(wc)
        ax.axis("off")
        st.pyplot(fig)

        # ===== Emoji Analysis =====
        st.subheader("😄 Emoji Usage in Reviews")
        emoji_df = review_helper.emoji_analysis(df)
        st.dataframe(emoji_df.head(10))

else:
    st.info("📂 Upload a file to start analysis.")