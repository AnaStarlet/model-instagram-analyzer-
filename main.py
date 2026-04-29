import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
from wordcloud import WordCloud
import matplotlib.pyplot as plt

from analyzer import analyze_sentiment, classify_theme, calculate_priority_score

st.set_page_config(page_title="Insight Search", layout="wide")

@st.cache_data
def load_data():
    try:
        conn = sqlite3.connect('database/instagram_data.db')
        df = pd.read_sql("SELECT * FROM comments", conn)
        conn.close()
        return df
    except:
        return pd.DataFrame()

df = load_data()

st.title("Insight Search")

query = st.text_input("Введите текст")
run = st.button("Анализировать")

if run and query:
    res = pd.DataFrame([{'comment_text': query}])

    res['sentiment'] = analyze_sentiment(res['comment_text'].tolist())
    res['theme'] = res['comment_text'].apply(classify_theme)
    res['priority'] = res.apply(calculate_priority_score, axis=1)

    st.dataframe(res)

    fig = px.pie(res, names='sentiment')
    st.plotly_chart(fig)