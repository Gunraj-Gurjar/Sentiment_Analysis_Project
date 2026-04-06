import streamlit as st
import pandas as pd
from sentiment import get_sentiment

st.title("Sentiment Analysis App")

uploaded_file = st.file_uploader("Upload Reviews CSV", type=["csv"])

if uploaded_file:

    data = pd.read_csv(uploaded_file)

    st.write("Original Data")
    st.dataframe(data)

    data['Sentiment'] = data['Review'].apply(get_sentiment)

    st.write("Sentiment Output")
    st.dataframe(data)

    st.download_button(
        "Download Result",
        data.to_csv(index=False),
        "sentiment_output.csv"
    )

text = st.text_input("Enter Review")

if st.button("Check Sentiment"):

    result = get_sentiment(text)

    st.success(result)