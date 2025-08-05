import requests

API_key = "3432157adeb61daa2fd10d83f7309840"

def get_data(place,forecast_days=None,kind=None) :
    url =f"http://api.openweathermap.org/data/2.5/forecast?q={place}&appid={API_key}"
    response = requests.get(url)
    data = response.json()
    filtered_data = data['list']
    nr_values = 8 * forecast_days
    filtered_data = filtered_data[:nr_values]
    if kind == "temperature":
        filtered_data = [dict['main']['temp'] for dict in filtered_data]
    if kind == "sky":
        filtered_data = [dict['weather'][0]['main'] for dict in filtered_data]
    return filtered_data


if __name__ == "__main__":
    get_data()