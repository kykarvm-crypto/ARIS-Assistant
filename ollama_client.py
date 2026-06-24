import requests

from config.config import OLLAMA_URL
from config.settings import MODEL


class OllamaClient:


    def __init__(self):

         self.model = MODEL



    def set_model(self, model):

        self.model = model



    def generate(self, prompt):


        url = f"{OLLAMA_URL}/api/generate"


        payload = {

            "model": self.model,

            "prompt": prompt,

            "stream": False

        }


        response = requests.post(

            url,

            json=payload,

            timeout=300

        )


        response.raise_for_status()


        data = response.json()


        return data["response"]