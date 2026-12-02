import pytest

try:
    from lesson_08.yougile_api import YouGileProjectApi
except ModuleNotFoundError:
    from yougile_api import YouGileProjectApi


@pytest.fixture
def api():
    client = YouGileProjectApi()
    assert client.token, "Не задана переменная окружения YOUGILE_TOKEN"
    return client


@pytest.fixture
def created_project(api):
    """Фикстура создает проект перед тестом и удаляет его после."""
    payload = {"title": "AutoTest Base Project"}
    response = api.create_project(payload)
    assert response.status_code == 201
    project_id = response.json()["id"]

    yield project_id

    api.delete_project(project_id)


# --- 1. Тесты для [POST] /api-v2/projects ---


def test_create_project_positive(api):
    payload = {"title": "New API Project"}
    response = api.create_project(payload)

    assert response.status_code == 201
    body = response.json()
    assert "id" in body and len(body["id"]) > 0

    # Очищаем созданный проект для стабильности повторных запусков
    api.delete_project(body["id"])


def test_create_project_negative_empty_title(api):
    payload = {"title": ""}
    response = api.create_project(payload)

    assert response.status_code == 400
    body = response.json()
    assert "message" in body and len(body["message"]) > 0


# --- 2. Тесты для [GET] /api-v2/projects/{id} ---


def test_get_project_positive(api, created_project):
    response = api.get_project(created_project)

    assert response.status_code == 200
    body = response.json()
    assert body["id"] == created_project
    assert body["title"] == "AutoTest Base Project"


def test_get_project_negative_not_found(api):
    non_existent_id = "00000000-0000-0000-0000-000000000000"
    response = api.get_project(non_existent_id)

    assert response.status_code == 404
    body = response.json()
    assert "message" in body and len(body["message"]) > 0


# --- 3. Тесты для [PUT] /api-v2/projects/{id} ---


def test_update_project_positive(api, created_project):
    new_payload = {"title": "Updated Project Title"}
    response = api.update_project(created_project, new_payload)

    assert response.status_code == 200
    assert response.json()["id"] == created_project

    # Проверяем через GET, что название действительно обновилось
    get_resp = api.get_project(created_project)
    assert get_resp.json()["title"] == "Updated Project Title"


def test_update_project_negative_invalid_id(api):
    invalid_id = "invalid-id-12345"
    response = api.update_project(invalid_id, {"title": "New Name"})

    assert response.status_code == 404
    body = response.json()
    assert "message" in body and len(body["message"]) > 0
