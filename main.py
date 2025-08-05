import streamlit as st

st.title("Weather forecast for the next days ")
place = st.text_input("place: ")
days = st.slider("Forecast days", min_value=1, max_value=5,
                 help="Select the number of days you want to forecast")
option = st.selectbox("select data to view",
                      ("temperature","sky"))
st.subheader(f"{option} for the next {days} days in {place} ")

