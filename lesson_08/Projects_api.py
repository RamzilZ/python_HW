import requests


class ProjectApi:
    def __init__(self, url):
        self.url = url
        self.token = None  # сюда сохраним токен после логина

    def get_token(self, login='login', password="password"):
        resp = requests.post(
            self.url + '/auth/companies',
            json={"login": login, "password": password}
        )
        resp.raise_for_status()
        company_id = resp.json()["content"][0]["id"]
        print(f"company_id = {company_id!r}")
        creds = {
            "login": login,
            "password": password,
            "companyId": company_id
        }
        print("creds =", creds)
        resp = requests.post(self.url + '/auth/keys', json=creds)
        print(resp.status_code, resp.text)             # <- отладка
        resp.raise_for_status()
        self.token = resp.json()["key"]
        return self.token

    def _headers(self):
        return {"Authorization": f"Bearer {self.token}"}

    def get_project_list(self, params_to_add=None):
        resp = requests.get(
            self.url + '/projects',
            params=params_to_add,
            headers=self._headers()
        )
        print("Заголовки запроса:", dict(resp.request.headers))
        return resp.json()

    def create_project(self, title, users=None):
        project = {"title": title}
        if users:
            project["users"] = users
        resp = requests.post(
            self.url + '/projects',
            json=project,
            headers=self._headers()
        )
        resp.raise_for_status()
        return resp.json()

    def get_project(self, project_id):
        resp = requests.get(
            self.url + f'/projects/{project_id}',
            headers=self._headers()
        )
        resp.raise_for_status()
        return resp.json()

    def edit_project(self, project_id, new_title, users=None):
        body = {"title": new_title}
        if users:
            body["users"] = users
        resp = requests.put(
            self.url + f'/projects/{project_id}',
            json=body,
            headers=self._headers()
        )
        resp.raise_for_status()
        return self.get_project(project_id)

    def test_get_project_by_id(self, id, title):
        resp = requests.get(self.url + '/projects' + str(id))
        resp.raise_for_status()
        return resp.json()
