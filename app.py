import streamlit as st
import requests as req
from dotenv import load_dotenv
import os 
load_dotenv()

st.set_page_config(page_title="Bhai Ki Weather App",page_icon="🌤️")

API_KEY = os.getenv('WEATHER_API_KEY')

st.title('Chagan Weather App 🌤️')

st.write('Enter city name and click the button to fetch data')

city = st.text_input('Enter the city name').strip()
API_URL= f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric'


if(st.button('Fetch Weather Data')):
    res = req.get(API_URL)
    if(res.status_code == 200):
        #res is an object

        data = res.json() #Used to parse JSON 
        st.success('Weather data fetched successfully 🥳')
        # json data will be automatically get converted to compatible

        #Fetch weather details in variables
        temperature = data['main']['temp']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']
        weather = data['weather'][0]['main']
        country = data['sys']['country']

        st.subheader(f'Weather for {city},{country}')
        col1,col2= st.columns(2)
        col3,col4= st.columns(2)
        
        col1.metric('Temperature',f'🌡️{temperature}℃')
        col2.metric('Humidity is',f'💦{humidity}%')
        col3.metric('Wind speed',f'💨{wind_speed}m/s')
        col4.metric('Weather',f'⛈️{weather}')

    else:
        st.error('Invalid city name')

        
