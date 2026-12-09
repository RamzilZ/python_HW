from Projects_api import ProjectsAPI
from dotenv import load_dotenv
import os

load_dotenv()

api = ProjectsAPI("https://ru.yougile.com/api-v2")

# Проверка получения списка ключей
def test_get_token():
    login = os.getenv("login")
    password = os.getenv("password")
    company = os.getenv("companyId")
    token = api.get_token
    assert token

# Проверка создания проекта
def test_create_project():
    login = os.getenv("login")
    password = os.getenv("password")
    company = os.getenv("companyId")
    token = api.get_token
    title = 'Проект8'
    result = api.create_project


# Провека изменения проекта
def test_update_project():
    login = os.getenv("login")
    password = os.getenv("password")
    company = os.getenv("companyId")
    token = api.get_token
    new_title = 'Проект88'
    result = ("id")


# Проверка получения проекта по ID
def test_get_project_id():
    login = os.getenv("login")
    password = os.getenv("password")
    company = os.getenv("companyId")
    token = api.get_token
    found_project = 'id'

