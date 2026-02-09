import requests

class LoginApiClient:
    def __init__(self):
        self.token = None

    def _headers(self):
        if self.token:
            return {"Authorization" : f"Bearer {self.token}"}
        return {}    

    def login(self, username, password):
        response =  payload = {"username" : username, "password": password}
        response = requests.post("http://127.0.0.1:8000/api/token/", json = payload)

        if response.status_code == 200:
            self.token = response.json().get("access")
            return True
        return False
        