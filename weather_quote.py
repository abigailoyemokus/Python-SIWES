#Console Weather Application and Quote Generator#

import json
import random
import requests

GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"
QUOTE_URL = "https://zenquotes.io/api/random"

# Used if the quote API is unreachable, so the program never crashes.
BACKUP_QUOTES = [
    {"q": "The secret of getting ahead is getting started.", "a": "Mark Twain"},
    {"q": "It always seems impossible until it's done.", "a": "Nelson Mandela"},
    {"q": "Well begun is half done.", "a": "Aristotle"},
]

# Open-Meteo returns a numeric weather code; this translates it to text.
WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Slight snow",
    73: "Moderate snow",
    75: "Heavy snow",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    95: "Thunderstorm",
    96: "Thunderstorm with slight hail",
    99: "Thunderstorm with heavy hail",
}


def get_coordinates(city):
    """Convert a city name into (name, country, latitude, longitude)."""
    params = {"name": city, "count": 1, "language": "en", "format": "json"}
    response = requests.get(GEOCODE_URL, params=params, timeout=10)
    response.raise_for_status()      # raises an error for bad HTTP status
    data = response.json()           # JSON text -> Python dictionary

    # If the city isn't found, the "results" key is missing.
    if "results" not in data:
        return None

    place = data["results"][0]
    return place["name"], place.get("country", ""), place["latitude"], place["longitude"]


def get_weather(lat, lon):
    """Fetch current weather for the given coordinates."""
    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": True,
        "timezone": "auto",
    }
    response = requests.get(WEATHER_URL, params=params, timeout=10)
    response.raise_for_status()
    return response.json()["current_weather"]


def display_weather(city):
    """Look up a city, fetch its weather and print a neat report."""
    try:
        location = get_coordinates(city)
        if location is None:
            print(f"\nCity '{city}' not found. Check the spelling and try again.")
            return

        name, country, lat, lon = location
        weather = get_weather(lat, lon)

        description = WEATHER_CODES.get(weather["weathercode"], "Unknown")

        print("\n" + "=" * 40)
        print(f"  Weather in {name}, {country}")
        print("=" * 40)
        print(f"  Condition   : {description}")
        print(f"  Temperature : {weather['temperature']} °C")
        print(f"  Wind speed  : {weather['windspeed']} km/h")
        print(f"  Observed at : {weather['time']}")
        print("=" * 40)

    except requests.exceptions.ConnectionError:
        print("\nNo internet connection. Please check your network.")
    except requests.exceptions.Timeout:
        print("\nThe request timed out. Try again.")
    except requests.exceptions.RequestException as error:
        print(f"\nSomething went wrong with the request: {error}")
    except (KeyError, IndexError, ValueError):
        print("\nReceived unexpected data from the server.")


def get_quote():
    """Fetch a random quote; fall back to a local one if the API fails."""
    try:
        response = requests.get(QUOTE_URL, timeout=10)
        response.raise_for_status()
        data = response.json()       # a list containing one dictionary
        return data[0]["q"], data[0]["a"]
    except (requests.exceptions.RequestException, KeyError, IndexError, ValueError):
        backup = random.choice(BACKUP_QUOTES)
        return backup["q"], backup["a"]


def display_quote():
    """Print a quote in a readable format."""
    text, author = get_quote()
    print("\n" + "-" * 40)
    print(f'  "{text}"')
    print(f"      - {author}")
    print("-" * 40)


def save_history(city):
    """Save the searched city to a JSON file (practice with json.dump)."""
    try:
        with open("history.json", "r") as file:
            history = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        history = []

    history.append(city)
    with open("history.json", "w") as file:
        json.dump(history, file, indent=4)


def show_history():
    """Read and print previously searched cities from the JSON file."""
    try:
        with open("history.json", "r") as file:
            history = json.load(file)
        if not history:
            print("\nNo search history yet.")
            return
        print("\nSearch history:")
        for number, city in enumerate(history, start=1):
            print(f"  {number}. {city}")
    except (FileNotFoundError, json.JSONDecodeError):
        print("\nNo search history yet.")


def main():
    """Main menu loop."""
    print("=== Weather & Quote App ===")

    while True:
        print("\n1. Check weather")
        print("2. Get a random quote")
        print("3. View search history")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            city = input("Enter city name: ").strip()
            if city:
                display_weather(city)
                save_history(city)
            else:
                print("Please enter a city name.")
        elif choice == "2":
            display_quote()
        elif choice == "3":
            show_history()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 4.")


if __name__ == "__main__":
    main()