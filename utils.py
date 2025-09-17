# utils.py

def describe_weather(prediction):
    if prediction == "Sunny":
        return "☀️ It's going to be sunny! Enjoy your day."
    elif prediction == "Rainy":
        return "🌧 Take an umbrella! It might rain."
    else:
        return "☁️ Cloudy skies today."