# A Streamlit app to explore CORD-19 dataset with visualizations.
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

st.title("CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research papers")

df = pd.read_csv("metadata.csv/metadata.csv", low_memory=False)
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year

year_range = st.slider("Select year range", 2019, 2023, (2020, 2021))
filtered = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

st.subheader("Publications by Year")
counts = filtered['year'].value_counts().sort_index()
fig, ax = plt.subplots()
sns.barplot(x=counts.index, y=counts.values, ax=ax)
st.pyplot(fig)

st.subheader("Top Journals")
top_journals = filtered['journal'].value_counts().head(10)
fig, ax = plt.subplots()
sns.barplot(y=top_journals.index, x=top_journals.values, ax=ax)
st.pyplot(fig)
