#!/usr/bin/env python
# coding: utf-8

# In[2]:


import pickle
import streamlit as st
import pandas as pd



def recommend(movie):
    movie_index = movies[movies["title"] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    for i in movies_list:
        movie_id = i[0]
        recommended_movies.append(movies.iloc[i[0]].title)
    return recommended_movies


movies_dict = pickle.load(open('movies_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)
similarity = pickle.load(open('similarity.pkl', 'rb'))

st.title("🎬 Movie Recommendation System")
st.write("### Discover movies similar to your favorite ones")

selected_movie_name = st.selectbox(
    "Select a movie:",
    (movies["title"].values),
)

if st.button("Recommend"):
    recommendations = recommend(selected_movie_name)

    st.write("## 🔥 Top Recommended Movies")
    st.write("---")

    # Card with BLACK text
    for movie in recommendations:
        st.markdown(
            f"""
            <div style="
                padding:12px;
                margin:10px 0;
                background:#f0f0f5;
                border-radius:10px;
                font-size:18px;
                font-weight:600;
                border-left:5px solid #6c63ff;
                color:#000000;    /* BLACK TEXT */
            ">
                🎥 {movie}
            </div>
            """,
            unsafe_allow_html=True
        )


# In[ ]:




