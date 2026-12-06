import pandas as pd
import streamlit as st
#Backgorund EXTRA IDK HOW THIS WORKS SOMWHAT I KNOW AND SOMEWHAT DON'T
st.markdown(
    """
    <style>
    .stApp {
        background:
            radial-gradient(ellipse at 20% 25%, rgba(148, 163, 184, 0.22) 0%, transparent 45%),
            radial-gradient(ellipse at 75% 20%, rgba(148, 163, 184, 0.18) 0%, transparent 50%),
            radial-gradient(ellipse at 50% 60%, rgba(100, 116, 139, 0.16) 0%, transparent 55%),
            radial-gradient(ellipse at 85% 75%, rgba(148, 163, 184, 0.15) 0%, transparent 45%),
            linear-gradient(180deg, #070b19 0%, #0f172a 55%, #1e293b 100%);
        background-attachment: fixed;
    }
    </style>
    """,
    unsafe_allow_html=True,
)
import base64

with open(r"C:\Users\Fatim\OneDrive\Desktop\app dev\MAIN Song project\DARK CLOUDS.jpg", "rb") as f:
    img_b64 = base64.b64encode(f.read()).decode()

st.markdown(
    f"""
    <style>
    .stApp {{
        background-image: linear-gradient(rgba(10, 14, 26, 0.55), rgba(10, 14, 26, 0.7)),
                          url("data:image/jpeg;base64,{img_b64}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)
#QUESTION
st.markdown(
    "<h1 style='text-align: center; color: #770000;'>Are songs becoming repetitive?</h1>",
    unsafe_allow_html=True,
)
st.caption("By Fatima Shakib · Dataset: Music Streaming")
#DATA
@st.cache_data
def load_data():
    return pd.read_csv(r"C:\Users\Fatim\OneDrive\Desktop\app dev\MAIN Song project\music_tracks.csv")

df = load_data()
with st.expander("Peek at the raw data"):
    st.dataframe(df.head(20))
    st.write("Missing values:", df.isna().sum())

#CLEANING
clean = df.copy()

for col in ["track_id", "title", "artist", "genre"]:
    clean[col] = clean[col].str.strip()

clean["release_date"] = pd.to_datetime(clean["release_year"], format="%Y")
clean["duration_sec"] = clean["duration_sec"].fillna(clean["duration_sec"].median())
clean["streams_millions"] = clean["streams_millions"].fillna(clean["streams_millions"].median())
clean = clean.drop_duplicates().dropna(subset=["duration_sec", "streams_millions"])

st.markdown(
    "<h1 style='text-align: center; color: #770000;'>What I cleaned.</h1>",
    unsafe_allow_html=True,
)
st.write("The database had **23** missing in duration seconds and **19** was missing in stream millions out of **1000** rows. " \
"I filled the missing values with **219.0s** in duration seconds and for stream millions I used **96.74M**. " \
"In the addition of using the data to_datetime and drop_duplicate to complete the clean up.")

#BUILD CHARTS
st.markdown(
    "<h2 style='text-align: center; color: #770000;'>What the data shows</h2>",
    unsafe_allow_html=True,
)
col1, col2 = st.columns(2)

with col1:
    st.markdown(
        "<h3 style='text-align: center; color: #bb0000;'>Chart 1: Average Song Length Over Time</h3>",
        unsafe_allow_html=True,
    )
    st.line_chart(clean.groupby("release_year")["duration_sec"].mean(), color="#5d0c0c")

with col2:
    st.markdown(
        "<h3 style='text-align: center; color: #bb0000;'>Chart 2: Top 10 Most Repeated Song Titles</h3>",
        unsafe_allow_html=True,
    )
    st.bar_chart(clean["title"].value_counts().head(10), color="#4d0606")

col3, col4 = st.columns(2)

with col3:
    st.markdown(
        "<h3 style='text-align: center; color: #bb0000;'>Chart 3: Song Length vs. Streams</h3>",
        unsafe_allow_html=True,
    )
    st.scatter_chart(clean, x="duration_sec", y="streams_millions", color="#A02A2A")

with col4:
    st.markdown(
        "<h3 style='text-align: center; color: #bb0000;'>Chart 4: Average Streams by Genre</h3>",
        unsafe_allow_html=True,
    )
    st.area_chart(clean.groupby("genre")["streams_millions"].mean(), color="#971d1d")
#EVIDENCE

st.markdown(
    "<h3 style='text-align: center; color: #770000;'>The top 10 most repeated song titles</h3>",
    unsafe_allow_html=True,
)
top_titles = clean["title"].value_counts().head(10)
st.bar_chart(top_titles, color="#640e0e")

#ANSWER
st.markdown(
        "<h3 style='text-align: center; color: #770000;'>My answer</h3>",
        unsafe_allow_html=True,
    )
st.write("According to my chart above CLEARLY shows that songs are becoming repetitive. The top 10 most repeated song titles are all from the same year, 2020. " \
"This indicates that there is a lack of diversity in song in the data shown. Which shows how UNORGINAL they are when it comes to their title and probably there music.")