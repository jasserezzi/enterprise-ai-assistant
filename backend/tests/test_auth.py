from app.core.security import hash_password
from app.database.models import Organization, User


def test_register_user_success(client):
    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "newemployee@example.com",
            "password": "StrongPassword123!",
            "full_name": "Test Employee",
            "organization_name": "Test Organization",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["email"] == "newemployee@example.com"
    assert data["full_name"] == "Test Employee"
    assert data["role"] == "admin"
    assert "hashed_password" not in data

def test_register_duplicate_email(client):
    payload = {
        "email": "duplicate@example.com",
        "password": "StrongPassword123!",
        "full_name": "First User",
        "organization_name": "First Organization",
    }

    first_response = client.post(
        "/api/v1/auth/register",
        json=payload,
    )

    assert first_response.status_code == 201

    second_payload = {
        "email": "duplicate@example.com",
        "password": "AnotherPassword123!",
        "full_name": "Second User",
        "organization_name": "Second Organization",
    }

    second_response = client.post(
        "/api/v1/auth/register",
        json=second_payload,
    )

    assert second_response.status_code == 409
    assert second_response.json()["detail"] == "Email already registered"


def test_register_duplicate_organization(client):
    first_payload = {
        "email": "admin1@example.com",
        "password": "StrongPassword123!",
        "full_name": "Admin One",
        "organization_name": "Duplicate Company",
    }

    first_response = client.post(
        "/api/v1/auth/register",
        json=first_payload,
    )

    assert first_response.status_code == 201

    second_payload = {
        "email": "admin2@example.com",
        "password": "StrongPassword123!",
        "full_name": "Admin Two",
        "organization_name": "Duplicate Company",
    }

    second_response = client.post(
        "/api/v1/auth/register",
        json=second_payload,
    )

    assert second_response.status_code == 409
    assert second_response.json()["detail"] == "Organization already registered"


def test_register_invalid_email(client):
    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "not-an-email",
            "password": "StrongPassword123!",
            "full_name": "Test User",
            "organization_name": "Validation Company",
        },
    )

    assert response.status_code == 422


def test_login_success(client):
    registration_response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "login@example.com",
            "password": "StrongPassword123!",
            "full_name": "Login Test",
            "organization_name": "Login Test Company",
        },
    )

    assert registration_response.status_code == 201

    login_response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "login@example.com",
            "password": "StrongPassword123!",
        },
    )

    assert login_response.status_code == 200

    data = login_response.json()

    assert data["token_type"] == "bearer"
    assert isinstance(data["access_token"], str)
    assert len(data["access_token"]) > 0


def test_login_wrong_password(client):
    registration_response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "wrongpassword@example.com",
            "password": "StrongPassword123!",
            "full_name": "Password Test",
            "organization_name": "Password Test Company",
        },
    )

    assert registration_response.status_code == 201

    login_response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "wrongpassword@example.com",
            "password": "WrongPassword123!",
        },
    )

    assert login_response.status_code == 401
    assert login_response.json()["detail"] == "Incorrect email or password"


def test_get_current_user_without_token(client):
    response = client.get("/api/v1/auth/me")

    assert response.status_code in (401, 403)


def test_get_current_user_with_valid_token(client):
    client.post(
        "/api/v1/auth/register",
        json={
            "email": "profile@example.com",
            "password": "StrongPassword123!",
            "full_name": "Profile Test",
            "organization_name": "Profile Company",
        },
    )

    login_response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "profile@example.com",
            "password": "StrongPassword123!",
        },
    )

    assert login_response.status_code == 200

    token = login_response.json()["access_token"]

    profile_response = client.get(
        "/api/v1/auth/me",
        headers={
            "Authorization": f"Bearer {token}"
        },
    )

    assert profile_response.status_code == 200

    data = profile_response.json()

    assert data["email"] == "profile@example.com"
    assert data["full_name"] == "Profile Test"
    assert data["role"] == "admin"
    assert "hashed_password" not in data


def test_admin_can_access_admin_endpoint(client):
    client.post(
        "/api/v1/auth/register",
        json={
            "email": "admin@example.com",
            "password": "StrongPassword123!",
            "full_name": "Test Admin",
            "organization_name": "Admin Test Company",
        },
    )

    login_response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "admin@example.com",
            "password": "StrongPassword123!",
        },
    )

    assert login_response.status_code == 200

    token = login_response.json()["access_token"]

    response = client.get(
        "/api/v1/auth/admin-only",
        headers={
            "Authorization": f"Bearer {token}"
        },
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Welcome, administrator!"


def test_employee_cannot_access_admin_endpoint(client, test_db):
    organization = Organization(
        name="Employee Test Company"
    )

    test_db.add(organization)
    test_db.flush()

    employee = User(
        email="employee@example.com",
        hashed_password=hash_password("StrongPassword123!"),
        full_name="Test Employee",
        role="employee",
        organization_id=organization.id,
    )

    test_db.add(employee)
    test_db.commit()

    login_response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "employee@example.com",
            "password": "StrongPassword123!",
        },
    )

    assert login_response.status_code == 200

    token = login_response.json()["access_token"]

    response = client.get(
        "/api/v1/auth/admin-only",
        headers={
            "Authorization": f"Bearer {token}"
        },
    )

    assert response.status_code == 403
    assert response.json()["detail"] == "Administrator permissions required"


def test_get_current_user_with_invalid_token(client):
    response = client.get(
        "/api/v1/auth/me",
        headers={
            "Authorization": "Bearer invalid.fake.token"
        },
    )

    assert response.status_code == 401
    assert response.json()["detail"] == (
        "Invalid or expired authentication token"
    )
