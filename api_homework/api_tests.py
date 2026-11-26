
import requests


BASE_URL = "https://jsonplaceholder.typicode.com"


# Завдання 1. Отримати всі posts
def test_get_all_posts():
    response = requests.get(f"{BASE_URL}/posts")

    assert response.status_code == 200

    posts = response.json()

    assert isinstance(posts, list)
    assert len(posts) == 100

    print("Завдання 1: GET all posts - OK")


# Завдання 2. Отримати post за id
def test_get_post_by_id():
    response = requests.get(f"{BASE_URL}/posts/10")

    assert response.status_code == 200

    post = response.json()

    assert post["id"] == 10
    assert "userId" in post
    assert "id" in post
    assert "title" in post
    assert "body" in post

    print("Завдання 2: GET post by ID - OK")


# Завдання 3. Отримати todos користувача 2
def test_get_user_todos():
    response = requests.get(
        f"{BASE_URL}/todos",
        params={"userId": 2}
    )

    assert response.status_code == 200

    todos = response.json()

    assert isinstance(todos, list)
    assert len(todos) > 0
    assert all(todo["userId"] == 2 for todo in todos)

    print("Завдання 3: GET todos by userId - OK")


# Завдання 4. Створити новий post
def test_create_post():
    payload = {
        "title": "My new title",
        "body": "My new body",
        "userId": 1
    }

    response = requests.post(
        f"{BASE_URL}/posts",
        json=payload
    )

    assert response.status_code == 201

    created_post = response.json()

    assert created_post["title"] == payload["title"]
    assert created_post["body"] == payload["body"]
    assert "id" in created_post

    print("Завдання 4: POST create - OK")


# Завдання 5. Повне оновлення через PUT
def test_update_post():
    payload = {
        "id": 5,
        "title": "Updated title",
        "body": "Updated body",
        "userId": 1
    }

    response = requests.put(
        f"{BASE_URL}/posts/5",
        json=payload
    )

    assert response.status_code == 200

    updated_post = response.json()

    assert updated_post["id"] == 5
    assert updated_post["title"] == payload["title"]
    assert updated_post["body"] == payload["body"]
    assert updated_post["userId"] == payload["userId"]

    print("Завдання 5: PUT update - OK")


# Завдання 6. Часткове оновлення через PATCH
def test_partial_update_post():
    payload = {
        "title": "Patched title"
    }

    response = requests.patch(
        f"{BASE_URL}/posts/5",
        json=payload
    )

    assert response.status_code == 200

    patched_post = response.json()

    assert patched_post["title"] == payload["title"]

    print("Завдання 6: PATCH update - OK")


# Завдання 7. Видалити post
def test_delete_post():
    response = requests.delete(f"{BASE_URL}/posts/5")

    assert response.status_code in (200, 204)

    print("Завдання 7: DELETE post - OK")


# Завдання 8. Отримати неіснуючий post
def test_get_nonexistent_post():
    response = requests.get(f"{BASE_URL}/posts/999999")

    assert response.status_code == 404 or response.json() == {}

    print("Завдання 8: GET nonexistent post - OK")


# Завдання 9. POST без обов'язкових полів
def test_post_without_required_fields():
    response = requests.post(
        f"{BASE_URL}/posts",
        json={}
    )

    # JSONPlaceholder приймає порожній об'єкт
    # і повертає статус 201 та згенерований id.
    assert response.status_code == 201

    print("Завдання 9: POST empty body - OK")


# Завдання 10. GET із custom headers
def test_get_with_custom_headers():
    headers = {
        "User-Agent": "QA Student"
    }

    response = requests.get(
        f"{BASE_URL}/posts",
        headers=headers
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)

    print("Завдання 10: GET custom headers - OK")


if __name__ == "__main__":
    test_get_all_posts()
    test_get_post_by_id()
    test_get_user_todos()
    test_create_post()
    test_update_post()
    test_partial_update_post()
    test_delete_post()
    test_get_nonexistent_post()
    test_post_without_required_fields()
    test_get_with_custom_headers()

    print("\nУсі 10 завдань виконано успішно!")
