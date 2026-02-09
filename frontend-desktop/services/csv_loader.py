import requests

def csv_loader(file_path, api_client):
    try:
     with open(file_path) as file:
        files = {
           "csv_file": file
        }
        response = requests.post('http://127.0.0.1:8000/upload/' , files = files , headers = api_client._headers())
        response.raise_for_status()
        
     print("Response JSON: ", response.json())
     return response.json()
    
    except requests.exceptions.RequestException as e:
       print("Error: ",e) 

    except FileNotFoundError:
       print("File not found: ", file_path)   
