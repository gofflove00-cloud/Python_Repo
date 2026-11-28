import os

from dotenv import load_dotenv
import requests

load_dotenv()


class YouGileProjectApi:
    BASE_URL = "https://ru.yougile.com/api-v2"

    def __init__(self, token=None):
        self.token = token or os.getenv("YOUGILE_TOKEN")
        self.headers = {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json",
        }

    def create_project(self, payload):
        url = f"{self.BASE_URL}/projects"
        return requests.post(url, json=payload, headers=self.headers)

    def get_project(self, project_id):
        url = f"{self.BASE_URL}/projects/{project_id}"
        return requests.get(url, headers=self.headers)

    def update_project(self, project_id, payload):
        url = f"{self.BASE_URL}/projects/{project_id}"
        return requests.put(url, json=payload, headers=self.headers)

    def delete_project(self, project_id):
        """Мягкое удаление (архивация) проекта для очистки после теста."""
        return self.update_project(project_id, {"deleted": True})
