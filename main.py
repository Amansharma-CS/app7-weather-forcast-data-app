import streamlit as st
import plotly.express as px
from backend import get_data

st.title("Weather forecast for the next days ")
place = st.text_input("place: ")
days = st.slider("Forecast days", min_value=1, max_value=5,
                 help="Select the number of days you want to forecast")
option = st.selectbox("select data to view",
                      ("temperature","sky"))
st.subheader(f"{option} for the next {days} days in {place} ")

date = get_data(place,days,option)




d,t = get_data(days)

figure= px.line(x=d,y=t,labels={"x":"days","y":option})