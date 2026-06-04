import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page Layout config
st.set_page_config(page_title="Netflix Analytics Dashboard", layout="wide")
st.title("🎬 Netflix Global Data Analytics Dashboard")
st.markdown("Developed by Chitresh | Interactive EDA Portfolio Project")

# Data Load & Clean Function
@st.cache_data
def load_data():
    df = pd.read_csv('netflix_data.csv')
    df['director'] = df['director'].fillna('Unknown')
    df['cast'] = df['cast'].fillna('Unknown')
    df['country'] = df['country'].fillna('Unknown')
    df['rating'] = df['rating'].fillna(df['rating'].mode()[0])
    df['date_added'] = df['date_added'].str.strip()
    df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
    df['year_added'] = df['date_added'].dt.year
    df['duration_num'] = df['duration'].str.split(' ').str[0].astype(float)
    return df

df = load_data()

# ---- SIDEBAR FILTERS ----
st.sidebar.header("🎯 Dashboard Filters")
all_countries = sorted(df['country'].str.split(', ').explode().unique())
selected_country = st.sidebar.selectbox("Select Country", ["All Countries"] + list(all_countries))

if selected_country != "All Countries":
    filtered_df = df[df['country'].str.contains(selected_country)]
else:
    filtered_df = df

# ---- MAIN KPI METRICS ----
total_titles = filtered_df.shape[0]
total_movies = filtered_df[filtered_df['type'] == 'Movie'].shape[0]
total_tv_shows = filtered_df[filtered_df['type'] == 'TV Show'].shape[0]

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Total Titles Available", f"{total_titles:,}")
with col2:
    st.metric("Total Movies 🎥", f"{total_movies:,}")
with col3:
    st.metric("Total TV Shows 📺", f"{total_tv_shows:,}")

st.markdown("---")

# ---- DASHBOARD VISUALIZATIONS ----
row1_col1, row1_col2 = st.columns(2)

with row1_col1:
    st.subheader("📊 Content Type Share")
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.countplot(x='type', data=filtered_df, palette=['#E50914', '#221F1F'], ax=ax)
    st.pyplot(fig)

with row1_col2:
    st.subheader("📈 Content Growth Over Years")
    fig, ax = plt.subplots(figsize=(6, 4))
    growth = filtered_df['year_added'].value_counts().sort_index()
    sns.lineplot(x=growth.index, y=growth.values, marker='o', color='#E50914', ax=ax)
    plt.xlim(2010, 2021)
    st.pyplot(fig)

st.markdown("---")
row2_col1, row2_col2 = st.columns(2)

with row2_col1:
    st.subheader("🎭 Top Content Ratings")
    fig, ax = plt.subplots(figsize=(6, 4))
    top_ratings = filtered_df['rating'].value_counts().head(7)
    sns.barplot(x=top_ratings.values, y=top_ratings.index, palette='Reds_r', ax=ax)
    st.pyplot(fig)

with row2_col2:
    st.subheader("🍿 Top Genres Distribution")
    fig, ax = plt.subplots(figsize=(6, 4))
    genres = filtered_df.assign(listed_in=filtered_df['listed_in'].str.split(', ')).explode('listed_in')
    top_genres = genres['listed_in'].value_counts().head(7)
    sns.barplot(x=top_genres.values, y=top_genres.index, palette='dark:salmon_r', ax=ax)
    st.pyplot(fig)
