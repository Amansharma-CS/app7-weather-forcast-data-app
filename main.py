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

if place:
    # get the temperature plot
    try:
        filtered_data = get_data(place,days)

        if option == "temperature":
            # create a temperature plot
            temperatures = [dict['main']['temp'] /10 for dict in filtered_data]
            dates = [dict['dt_txt'] for dict in filtered_data]
            figure= px.line(x=dates,y=temperatures,labels={"x":"days","y":option})
            st.plotly_chart(figure)

        if option == "sky":
            images = {"Clear":"images/clear.png",
                      "Clouds":"images/cloud.png",
                      "Rain":"images/rain.png",
                      "Snow":"images/snow.png"}

            sky_conditions = [dict['weather'][0]['main'] for dict in filtered_data]
            image_paths = [images[condition]for condition in sky_conditions]
            st.image(image_paths,width=115)
    except KeyError:
        st.write("No data found for the selected place")