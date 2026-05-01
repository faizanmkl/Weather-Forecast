import requests
import gradio as gr

# ===================================
# Paste Your OpenWeather API Key Here
# ===================================
API_KEY = "0e8b0b47a6a1c85e629163faa4edfbbb"

# ===================================
# Weather Function
# ===================================
def get_weather(city):

    if not city:
        return "Please enter a city name."

    city = city.strip()

    # API URL
    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params)
        data = response.json()

        # Error handling
        if response.status_code != 200:
            message = data.get("message", "Unknown error")
            return f"Error: {message}"

        # Extract weather data
        city_name = data["name"]
        country = data["sys"]["country"]

        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]

        weather = data["weather"][0]["main"]
        description = data["weather"][0]["description"]

        wind_speed = data["wind"]["speed"]

        result = f"""
🌍 City: {city_name}, {country}

🌡 Temperature: {temperature} °C
🤗 Feels Like: {feels_like} °C

☁ Weather: {weather}
📝 Description: {description}

💧 Humidity: {humidity}%

🌬 Wind Speed: {wind_speed} m/s
"""

        return result

    except Exception as e:
        return f"Something went wrong:\n{str(e)}"

# ===================================
# Gradio Interface
# ===================================
demo = gr.Interface(
    fn=get_weather,
    inputs=gr.Textbox(
        label="Enter City Name",
        placeholder="Example: London"
    ),
    outputs=gr.Textbox(label="Weather Information"),
    title="🌤 Worldwide Weather Forecast App",
    description="Get live weather updates for any city in the world.",
    theme="soft"
)

# Launch App
demo.launch()