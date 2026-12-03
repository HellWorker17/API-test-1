import requests

class JsonPlaceholderAPI:
    def __init__(self):
        self.base_url = "https://jsonplaceholder.typicode.com"
        # Сайт, который проверяет токены
        self.auth_url = "https://httpbin.org" 

    def get_post(self, post_id):
        url = f"{self.base_url}/posts/{post_id}"
        return requests.get(url)

    def create_post(self, data):
        url = f"{self.base_url}/posts"
        return requests.post(url, json=data)

    def get_secret_info(self, token=None):
        url = f"{self.auth_url}/bearer"
        
        # Если токен передан - шлем его. Если нет - шлем пустоту
        if token:
            headers = {"Authorization": f"Bearer {token}"}
            return requests.get(url, headers=headers)
        else:
            return requests.get(url) # Запрос без заголовка
        