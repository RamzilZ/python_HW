import requests

class ProjectsAPI:
    # Инициализация
    def __init__(self, url):
        self.url = url

    # Получение ID компании
    def get_company_id(self):
        url = 'https://ru.yougile.com/api-v2'
        auth = {
            "login": 'login',
            "password": 'password',
            "name": 'name company'
        }
        resp = requests.post(url + '/auth/companies', json=auth)
        company_id = resp.json()["content"][0]["id"]
        return company_id

    # Получение списка ключей
    def get_token(self):
        body = {
            "login": login,
            "password": password,
            "companyId": company_id
        }
        resp = requests.post(self.url + '/auth/keys/get', json=body)
        return resp.json()["user_token"]

    # Создание проект
    def create_project(self, project_id):
        token = self.get_token
        my_headers = {
            "Content-Type" : "application/json",
            "Authorization" : "Bearer "+ token
        }
        project = {
            "title": 'Проект8'
        }
        resp = requests.post(self.url + '/projects', json=project, headers=my_headers)
        assert resp.status_code == 200
        return resp.json()["id"]

    # Изменение проекта
    def update_project(self, id):
        token = self.get_token
        my_headers = {
            "Content-Type": "application/json",
            "Authorization": "Bearer "+ token
        }
        new_project = {
            "title": 'Проект88'
        }
        resp = requests.put(self.url + f'/projects/{id}', json=new_project, headers=my_headers)

    # Получение проекта по ID
    def get_project_id(self, id):
        token = self.get_token
        my_headers = {
            "Content-Type": "application/json",
            "Authorization": "Bearer "+ token
        }
        resp = requests.get(self.url + f'/projects/{id}', headers=my_headers)
        return resp.json()
