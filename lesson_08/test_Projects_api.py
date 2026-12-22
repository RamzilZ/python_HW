import pytest
from project_api import ProjectApi


URL = "https://ru.yougile.com/api-v2"
LOGIN = "login"
PASSWORD = "password"


@pytest.fixture(scope="session")
def api():
    api = ProjectApi(URL)
    api.get_token(LOGIN, PASSWORD)
    return api


def test_get_project(api):
    body = api.get_project_list()
    assert "content" in body         # структура с пагинацией
    assert len(body["content"]) > 0


def test_create_project(api):
    title = "Проект0"
    users = {
        "b37c5970-a372-4079-9001-fb817b319d4c": "admin"
    }
    result = api.create_project(title, users=users)
    assert "id" in result
    # Проверяем, что проект реально создан с нужным названием
    new_project = api.get_project(result["id"])
    assert new_project["title"] == title
    # Проверяем, что роль сохранилась
    created = api.get_project(result["id"])
    assert created["users"]["b37c5970-a372-4079-9001-fb817b319d4c"] == "admin"


def test_edit(api):
    admin_id = "b37c5970-a372-4079-9001-fb817b319d4c"
    users = {admin_id: "admin"}
    result = api.create_project("Проект0", users=users)
    new_id = result['id']
    edited = api.edit_project(new_id, "Проект01", users=users)
    print(edited)
    fetched = api.get_project(new_id)
    assert fetched["title"] == "Проект01"


def test_get_project_by_id(api):
    admin_id = "b37c5970-a372-4079-9001-fb817b319d4c"
    users = {admin_id: "admin"}
    title = "ПроектID"

    # 1. Создаём проект
    created = api.create_project(title, users=users)
    project_id = created["id"]
    # 2. Получаем проект по ID
    fetched = api.get_project(project_id)

    # 3. Проверяем
    assert fetched["id"] == project_id
    assert fetched["title"] == title
