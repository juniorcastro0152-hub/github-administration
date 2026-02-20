# joke-generator.py

import requests
import json

def fetch_joke():
    try:
        response = requests.get('https://official-joke-api.appspot.com/random_joke')
        response.raise_for_status()  # Raise an error for bad responses
        joke = response.json()
        formatted_joke = f"{joke['setup']} \n{joke['punchline']}"
        return formatted_joke
    except requests.exceptions.RequestException as e:
        return f"Error fetching joke: {e}"

if __name__ == '__main__':
    print(fetch_joke())