import streamlit as st

# Background + style
page_bg = """
<style>

.stApp{
background-image:url("https://images.unsplash.com/photo-1489599849927-2ee91cede3ba");
background-size:cover;
background-position:center;
background-repeat:no-repeat;
}

div[data-testid="stHeader"]{
background: rgba(0,0,0,0);
}

h1,p,label{
color:white !important;
}

/* Result box */
.result-box{
background-color:rgba(0,0,0,0.6);
padding:20px;
border-radius:15px;
margin-top:20px;
color:white;
font-size:22px;
}

/* Button style */
.stButton > button{
width:100%;
background-color:#e63946;
color:white;
font-size:18px;
border-radius:10px;
height:50px;
border:none;
}

.stButton > button:hover{
background-color:#c1121f;
}

</style>
"""

st.markdown(page_bg, unsafe_allow_html=True)

# Title
st.title("🎬 Movie Recommendation App")

st.write("Find a movie based on your preferences!")

# Name
name = st.text_input("Enter your name")

# Age
age = st.number_input(
    "Enter your age",
    min_value=1,
    max_value=100
)

# Genre
genre = st.selectbox(
    "Choose movie genre",
    ["Action","Comedy","Romance","Horror","Animation"]
)

# Slider
rating = st.slider(
    "Choose movie excitement level ⭐",
    1,5,3
)

# Recommendation button
if st.button("🍿 Get Recommendation"):

    movie=""

    if genre=="Action":
        movie="🔥 Mission Impossible"

    elif genre=="Comedy":
        movie="😂 Home Alone"

    elif genre=="Romance":
        movie="💕 The Notebook"

    elif genre=="Horror":
        movie="👻 The Conjuring"

    elif genre=="Animation":
        movie="🎨 Inside Out"

    st.markdown(
    f"""
    <div class="result-box">
    <h3>Hi {name}! Here is your movie recommendation:</h3>

    <p>{movie}</p>

    <p>⭐ Excitement Level: {rating}/5</p>
    </div>
    """,
    unsafe_allow_html=True
    )

    st.balloons()