import requests

def history_reader(api_client):
    try:
     response = requests.get('http://127.0.0.1:8000/history/', headers = api_client._headers())
     response.raise_for_status()
     return response.json()
    
    except requests.exceptions.RequestException as e:
       print("Error: ", e)