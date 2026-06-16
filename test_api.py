import pytest
import allure

@allure.feature("Users")
@allure.story("Получение пользователя")
@pytest.mark.parametrize("user_id", [1, 2, 3])
def test_get_user(api, user_id):
    with allure.step(f"Делаем GET запрос /users/{user_id}"):
        response = api.get(f"{api.base_url}/users/{user_id}")

    with allure.step("Проверяем статус код 200"):
        assert response.status_code == 200

    with allure.step("Проверяем id в ответе"):
        assert response.json()["id"] == user_id

    with allure.step("Проверяем что email не пустой"):
        assert response.json()["email"] != ""


@allure.feature("Users")
@allure.story("Проверка username")
@pytest.mark.parametrize("user_id, expected_username", [
    (1, "Bret"),
    (2, "Antonette"),
    (3, "Samantha"),
])
def test_user_username(api, user_id, expected_username):
    with allure.step(f"Делаем GET запрос /users/{user_id}"):
        response = api.get(f"{api.base_url}/users/{user_id}")

    with allure.step(f"Проверяем username == {expected_username}"):
        assert response.json()["username"] == expected_username


@allure.feature("Posts")
@allure.story("Создание поста")
@pytest.mark.parametrize("title, body", [
    ("First post", "First post body"),
    ("Second post", "Second post body"),
])
def test_create_post(api, title, body):
    with allure.step("Отправляем POST запрос"):
        new_post = {"title": title, "body": body, "userId": 1}
        response = api.post(f"{api.base_url}/posts", json=new_post)

    with allure.step("Проверяем статус 201"):
        assert response.status_code == 201

    with allure.step("Проверяем данные в ответе"):
        data = response.json()
        assert data["title"] == title
        assert data["body"] == body