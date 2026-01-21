import streamlit as st
import pickle
import requests
from requests.adapters import HTTPAdapter    #---changes
from requests.packages.urllib3.util.retry import Retry
import time   #changed till here

# Create a requests session with retries
session = requests.Session()
retries = Retry(total=3, backoff_factor=1, status_forcelist=[500, 502, 503, 504])
session.mount("https://", HTTPAdapter(max_retries=retries))
HEADERS = {"User-Agent": "Mozilla/5.0"}  # mimic browser

# Load movies and similarity
movies_df=pickle.load(open('movie.pkl','rb'))  #1:43 min
movies_list=movies_df['title'].values
similarity=pickle.load(open('similarity.pkl','rb'))



#def fetch_poster(movie_id):
#    response= requests.get('https://api.themoviedb.org/3/movie/{}?api_key=f5a269d8f23457abb2a3bffe30ebbe6a&language=en-US'.format(movie_id))
 #   data=response.json()
  #  st.text('https://api.themoviedb.org/3/movie/{}?api_key=f5a269d8f23457abb2a3bffe30ebbe6a&language=en-US'.format(movie_id))
   # return "https://image.tmdb.org/t/p/w500/"+data['poster_path']

def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=f5a269d8f23457abb2a3bffe30ebbe6a&language=en-US"
    try:
        response = session.get(url, headers=HEADERS, timeout=10)
        data = response.json()
        poster_path = data.get("poster_path")
        if poster_path:
            return "https://image.tmdb.org/t/p/w500/" + poster_path
        else:
            return "https://via.placeholder.com/500x750?text=No+Poster"
    except requests.exceptions.RequestException as e:
        print(f"Error fetching poster for {movie_id}: {e}")
        return "https://via.placeholder.com/500x750?text=No+Poster"


def recommend(movie_name):
    movie_index = movies_df[movies_df['title'] == movie_name].index[0]
    distances = similarity[movie_index]
    movies_list_sorted = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies=[]
    recommended_movies_posters=[]

    for i in movies_list_sorted:
        movie_id=movies_df.iloc[i[0]].movie_id
        recommended_movies.append(movies_df.iloc[i[0]].title)
        time.sleep(0.3)  # small delay to avoid hitting API too fast
        # fetch poster from API
        recommended_movies_posters.append(fetch_poster(movie_id))
    return recommended_movies,recommended_movies_posters


st.title("movie Recommender  system")

#option drop down
selected_movie_name=st.selectbox(
    'select your movie',
    movies_list
)

#button
#if st.button('Recommend'):
 #   name,posters= recommend(selected_movie_name)

  #  col1,col2,col3,col4,col5=st.columns(5)
   # with col1:
    #    st.text(name[0])
     #   st.image(posters[0])
    #with col2:
     #   st.text(name[1])
      #  st.image(posters[1])
    #with col3:
     #   st.text(name[2])
      #  st.image(posters[2])
    #with col4:
     #   st.text(name[3])
      #  st.image(posters[3])
    #with col5:
     #   st.text(name[4])
      #  st.image(posters[4])

if st.button('Recommend'):
    names, posters = recommend(selected_movie_name)
    cols = st.columns(5)
    for col, name, poster in zip(cols, names, posters):
        with col:
            st.text(name)
            st.image(poster)
#2:01

