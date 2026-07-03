import pytest
from django.urls import reverse
from rest_framework.test import APIClient


@pytest.mark.django_db
def test_user_can_register_and_receive_tokens():
    client = APIClient()
    response = client.post(
        reverse("accounts:register"),
        {
            "username": "student1",
            "email": "student1@example.com",
            "password": "StrongPass123!",
            "password_confirm": "StrongPass123!",
            "first_name": "Student",
            "last_name": "One",
        },
        format="json",
    )

    assert response.status_code == 201
    assert response.data["access"]
    assert response.data["refresh"]
    assert response.data["user"]["username"] == "student1"


@pytest.mark.django_db
def test_registered_user_can_login_and_read_profile():
    client = APIClient()
    client.post(
        reverse("accounts:register"),
        {
            "username": "student2",
            "email": "student2@example.com",
            "password": "StrongPass123!",
            "password_confirm": "StrongPass123!",
        },
        format="json",
    )

    login_response = client.post(
        reverse("accounts:login"),
        {"username": "student2", "password": "StrongPass123!"},
        format="json",
    )

    assert login_response.status_code == 200
    client.credentials(HTTP_AUTHORIZATION=f"Bearer {login_response.data['access']}")
    profile_response = client.get(reverse("accounts:profile"))

    assert profile_response.status_code == 200
    assert profile_response.data["email"] == "student2@example.com"

