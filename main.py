import streamlit as st
import pickle
import pandas as pd
import requests

def fetch_poster(movie_id):
    url = "https://api.themoviedb.org/3/movie/{}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US".format(movie_id)
    data = requests.get(url)
    data = data.json()
    poster_path = data['poster_path']
    full_path = "https://image.tmdb.org/t/p/w500/" + poster_path
    return full_path


def recommend(movie):
    movie_index = movies_list[movies_list['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_lists = sorted(list(enumerate(distances)), reverse=True, key=lambda x:x[1])

    recommended_movies_names = []
    recommended_movie_posters = []
    for i in movies_lists[1:6]:
        movie_id = movies_list.iloc[i[0]]['movie_id']
        recommended_movie_posters.append(fetch_poster(movie_id))
        recommended_movies_names.append(movies_list.iloc[i[0]].title)
    return recommended_movies_names, recommended_movie_posters

similarity = pickle.load(open('similarity.pkl', 'rb'))
movies_list = pickle.load(open('movies.pkl', 'rb'))
movies_lists = movies_list['title'].tolist()
st.title('Movie Recommender System')
selected_movie_name = st.selectbox(
    "Type or select a movie from the dropdown",
    movies_lists
)

if st.button('Recommend'):
    recommended_movie_names, recommended_movie_posters = recommend(selected_movie_name)
    cols = st.columns(5)

    for idx, col in enumerate(cols):
        with col:
            with st.container():
                st.image(recommended_movie_posters[idx], width=150)
                st.text(recommended_movie_names[idx])
