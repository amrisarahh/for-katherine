import requests

# An API key is optional: the "On this day" feed also works without one.
# To use a key, create api_key.py containing:  API_ACCESS_KEY = "Bearer <your token>"
try:
    from api_key import API_ACCESS_KEY
except ImportError:
    API_ACCESS_KEY = None


def get_events(date):
    url = 'https://api.wikimedia.org/feed/v1/wikipedia/en/onthisday/all/' + date

    headers = {
        'User-Agent': 'This Day in History'
    }
    if API_ACCESS_KEY and 'YOUR_API_TOKEN' not in API_ACCESS_KEY:
        headers['Authorization'] = API_ACCESS_KEY

    response = requests.get(url, headers=headers)
    data = response.json()
    return data
