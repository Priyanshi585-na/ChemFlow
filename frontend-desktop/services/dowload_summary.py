from services.history_reader import history_reader
import requests

def download_summary(api_client , save_path = "summary_report.pdf"):
    history = history_reader(api_client)
    id_ = history[0]['id']
    try:
      response = requests.get(f"http://127.0.0.1:8000/summary-pdf/{id_}", headers= api_client._headers())
      response.raise_for_status()

      with open(save_path, "wb") as f:
         f.write(response.content)

      print(f"Downloaded {save_path}")
    except requests.exceptions.RequestException as e:
       print(f"Download failed, e")   

