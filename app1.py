import streamlit as st
import pickle 
import pandas as pd 
import requests


api = "25440acf35e1735dbed6afdea6af2664"
similarity = pickle.load(open("simi.pkl","rb"))
movie_dict = pickle.load(open("movie_dict.pkl", "rb"))
movies= pd.DataFrame(movie_dict)


def fetch_poster(movie_id):
    url = "https://api.themoviedb.org/3/movie/{}?api_key={}&language=en-US".format(movie_id,api)

    try:
        response = requests.get(url, timeout=20)
        response.raise_for_status()

        data = response.json()

        return "https://image.tmdb.org/t/p/w500/" + data["poster_path"]

    except requests.exceptions.RequestException as e:
        print("API Error:", e)
        return  None


def recommend(movie):
    recommend_movie = []
    recommand_poster =[]
    movie_id = movies[movies["title"] == movie].index[0]
    movies_list =sorted(list(enumerate(similarity[movie_id])),reverse = True ,key =(lambda x:x[1]))[1:6]
    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id
        recommend_movie.append((movies.iloc[i[0]].title))
        recommand_poster.append(fetch_poster(movie_id))
    return recommend_movie,recommand_poster


st.title("Movie Recommender System")
option = st.selectbox( "Type or select a movie from the dropdown--", movies["title"].values )

if st.button("Recommend"):
    names, posters = recommend(option)

    for i in range(len(names)):
        st.write(names[i])

        if posters[i]:
            st.image(posters[i])
        else:
            st.write("Poster unavailable")
    # col1,col2,col3 ,col4, col5 =st.columns(5)
    # with col1 :
    #     st.header(name[0])
    #     st.image(poster[0])
    # with col2 :
    #         st.header(name[1])
    #         st.image(poster[1])
    # with col3 :
    #         st.header(name[2])
    #         st.image(poster[2])
    # with col4 :
    #         st.header(name[3])
    #         st.image(poster[3])
 
    # with col5 :
    #             st.header(name[4])
    #             st.image(poster[4])    