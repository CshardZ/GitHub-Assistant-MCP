from dotenv import load_dotenv
import httpx
import os

load_dotenv()


class GithubClient:
    def __init__(self):
        GITHUB_ACCESS_TOKEN = os.getenv("GITHUB_ACCESS_TOKEN")
        GITHUB_RESTAPI_URL = os.getenv("GITHUB_RESTAPI_URL")
        self.client = httpx.Client(
            base_url=GITHUB_RESTAPI_URL,
            headers={
                "Authorization": f"Bearer {GITHUB_ACCESS_TOKEN}",
            },
        )
        self.GITHUB_USERNAME = self._set_username()

    def _set_username(self):
        response = self.client.get("/user")
        return response.json()['login']

    def close(self):
        self.client.close()
