import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

st.title("CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research papers")

# Load data
def load_data():
    df = pd.read_csv('metadata.csv')
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df['year'] = df['publish_time'].dt.year
    df['abstract_word_count'] = df['abstract'].fillna('').apply(lambda x: len(x.split()))
    return df

df = load_data()

# Sidebar filters
years = df['year'].dropna().astype(int)
if not years.empty:
    min_year, max_year = years.min(), years.max()
    year_range = st.slider("Select year range", int(min_year), int(max_year), (int(min_year), int(max_year)))
    df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

# Show data sample
st.subheader("Sample Data")
st.dataframe(df[['title', 'publish_time', 'journal', 'source_x', 'abstract_word_count']].head(20))

# Publications by year
st.subheader("Publications by Year")
year_counts = df['year'].value_counts().sort_index()
fig1, ax1 = plt.subplots()
sns.barplot(x=year_counts.index, y=year_counts.values, ax=ax1, palette='Blues')
ax1.set_title('Publications by Year')
st.pyplot(fig1)

# Top journals
st.subheader("Top 10 Journals")
top_journals = df['journal'].value_counts().head(10)
fig2, ax2 = plt.subplots()
sns.barplot(y=top_journals.index, x=top_journals.values, ax=ax2, palette='Greens')
ax2.set_title('Top 10 Journals')
st.pyplot(fig2)

# Word cloud of paper titles
st.subheader("Word Cloud of Paper Titles")
titles = ' '.join(df['title'].dropna().astype(str))
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(titles)
fig3, ax3 = plt.subplots(figsize=(10, 5))
ax3.imshow(wordcloud, interpolation='bilinear')
ax3.axis('off')
st.pyplot(fig3)

# Distribution by source_x
st.subheader("Top 10 Sources")
source_counts = df['source_x'].value_counts().head(10)
fig4, ax4 = plt.subplots()
sns.barplot(y=source_counts.index, x=source_counts.values, ax=ax4, palette='Purples')
ax4.set_title('Top 10 Sources')
st.pyplot(fig4)

# Run the app with: streamlit run cord19_app.py
