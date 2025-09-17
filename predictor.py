# predictor.py

def predict_weather(temp, humidity, wind):
    """
    Simple rule-based weather predictor.
    Returns 'Sunny', 'Rainy', or 'Cloudy'.
    """
    if temp > 25 and humidity < 60 and wind < 15:
        return "Sunny"
    elif humidity > 70 or wind > 20:
        return "Rainy"
    else:
        return "Cloudy"