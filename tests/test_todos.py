import pytest

def test_create_todo(client, test_token):
    response = client.post(
        "/todos/",
        json={
            "title": "Test todo",
            "description": "Test description",
            "completed": False
        },
        headers={"Authorization": f"Bearer {test_token}"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test todo"
    assert data["description"] == "Test description"
    assert data["completed"] == False
    assert "id" in data
    assert "user_id" in data

def test_create_todo_without_token(client):
    response = client.post(
        "/todos/",
        json={
            "title": "No token todo",
            "description": "Should fail",
            "completed": False
        }
    )
    assert response.status_code == 401

def test_get_all_todos(client, test_token):
    response = client.get(
        "/todos/",
        headers={"Authorization": f"Bearer {test_token}"}
    )
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_todo_by_id(client, test_token):
    # Avval todo yaratamiz
    create_response = client.post(
        "/todos/",
        json={"title": "Find me", "description": "Find this todo", "completed": False},
        headers={"Authorization": f"Bearer {test_token}"}
    )
    todo_id = create_response.json()["id"]
    
    # ID bo'yicha qidirish
    response = client.get(
        f"/todos/{todo_id}",
        headers={"Authorization": f"Bearer {test_token}"}
    )
    assert response.status_code == 200
    assert response.json()["id"] == todo_id

def test_get_todo_not_found(client, test_token):
    response = client.get(
        "/todos/99999",
        headers={"Authorization": f"Bearer {test_token}"}
    )
    assert response.status_code == 404
    assert "Todo topilmadi" in response.json()["detail"]

def test_update_todo(client, test_token):
    # Avval todo yaratamiz
    create_response = client.post(
        "/todos/",
        json={"title": "Before update", "description": "Old desc", "completed": False},
        headers={"Authorization": f"Bearer {test_token}"}
    )
    todo_id = create_response.json()["id"]
    
    # Yangilash
    response = client.put(
        f"/todos/{todo_id}",
        json={"title": "After update", "completed": True},
        headers={"Authorization": f"Bearer {test_token}"}
    )
    assert response.status_code == 200
    assert response.json()["title"] == "After update"
    assert response.json()["completed"] == True

def test_delete_todo(client, test_token):
    # Avval todo yaratamiz
    create_response = client.post(
        "/todos/",
        json={"title": "To be deleted", "description": "Delete me", "completed": False},
        headers={"Authorization": f"Bearer {test_token}"}
    )
    todo_id = create_response.json()["id"]
    
    # O'chirish
    response = client.delete(
        f"/todos/{todo_id}",
        headers={"Authorization": f"Bearer {test_token}"}
    )
    assert response.status_code == 200
    assert response.json()["message"] == "Todo o'chirildi"
    
    # O'chirilganligini tekshirish
    get_response = client.get(
        f"/todos/{todo_id}",
        headers={"Authorization": f"Bearer {test_token}"}
    )
    assert get_response.status_code == 404