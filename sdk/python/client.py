import requests
from .models import Decision
from .utils import retry

class FirewallClient:
    def __init__(self, base_url):
        self.base_url = base_url

    @retry
    def query(self, prompt):
        res = requests.post(f"{self.base_url}/v1/query", json={"prompt": prompt})
        return Decision(**res.json())
