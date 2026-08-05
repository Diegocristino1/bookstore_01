def test_register_user(client):
    payload = {
        "email": "user@example.com",
        "full_name": "Test User",
        "password": "securepassword123",
    }

    response = client.post("/auth/register", json=payload)

    assert response.status_code == 201
    data = response.json()
    assert data["email"] == payload["email"]
    assert data["full_name"] == payload["full_name"]
    assert data["is_active"] is True
    assert "id" in data
    assert "hashed_password" not in data
    assert "password" not in data


def test_register_duplicate_email(client):
    payload = {
        "email": "duplicate@example.com",
        "full_name": "Duplicate User",
        "password": "securepassword123",
    }

    first_response = client.post("/auth/register", json=payload)
    second_response = client.post("/auth/register", json=payload)

    assert first_response.status_code == 201
    assert second_response.status_code == 400
    assert second_response.json()["detail"] == "Email already registered"


def test_login_success(client):
    email = "login@example.com"
    password = "securepassword123"

    client.post(
        "/auth/register",
        json={"email": email, "full_name": "Login User", "password": password},
    )

    response = client.post(
        "/auth/login",
        data={"username": email, "password": password},
    )

    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_login_invalid_credentials(client):
    response = client.post(
        "/auth/login",
        data={"username": "missing@example.com", "password": "wrongpassword"},
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Incorrect email or password"


def test_get_current_user(client):
    email = "me@example.com"
    password = "securepassword123"

    client.post(
        "/auth/register",
        json={"email": email, "full_name": "Current User", "password": password},
    )

    login_response = client.post(
        "/auth/login",
        data={"username": email, "password": password},
    )
    token = login_response.json()["access_token"]

    response = client.get(
        "/auth/me",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    data = response.json()
    assert data["email"] == email
    assert data["full_name"] == "Current User"


def test_get_current_user_unauthorized(client):
    response = client.get("/auth/me")
    assert response.status_code == 401
