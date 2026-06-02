import pytest
from app.schemas import UserCreate

def test_register(client):
    response = client.post("/auth/register", json={
        "email": "newuser@example.com",
        "username": "newuser",
        "password": "newpass123"
    })
    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"

def test_register_duplicate_email(client, test_user):
    response = client.post("/auth/register", json={
        "email": "test@example.com",
        "username": "another",
        "password": "pass123"
    })
    assert response.status_code == 400
    assert "Email yoki username allaqachon mavjud" in response.json()["detail"]

def test_login_success(client, test_user):
    response = client.post("/auth/login", data={
        "username": "testuser",
        "password": "testpass"
    })
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_login_wrong_password(client, test_user):
    response = client.post("/auth/login", data={
        "username": "testuser",
        "password": "wrongpass"
    })
    assert response.status_code == 401
    assert "Username yoki parol xato" in response.json()["detail"]