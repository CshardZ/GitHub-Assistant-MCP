from dotenv import load_dotenv
import httpx
import os

load_dotenv()


class GithubClient:
    def __init__(self):
        self.GITHUB_ACCESS_TOKEN = os.getenv("GITHUB_ACCESS_TOKEN")
        self.GITHUB_RESTAPI_URL = os.getenv("GITHUB_RESTAPI_URL")
        self.client = httpx.Client(
            base_url=self.GITHUB_RESTAPI_URL,
            headers={
                "Authorization": f"Bearer {self.GITHUB_ACCESS_TOKEN}",
            },
        )
        self.GITHUB_USERNAME = self._set_username()

    def _set_username(self):
        response = self.client.get("/user")
        response.raise_for_status()
        return response.json()['login']

    def close(self):
        self.client.close()
