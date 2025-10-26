from django.test import TestCase
import pytest
from rest_framework.test import APIClient
from django.urls import reverse


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def user():
    from app.models import Users

    user = Users.objects.create(name="test", status="user")
    return user


@pytest.mark.django_db
def test_user(user):
    assert user.name == "test"
    assert user.status == "user"


@pytest.mark.django_db
def test_report_endpoint(api_client, user):
    response = api_client.get("/api/users/")
    assert response.status_code == 200


# @pytest.mark.djangp_db
# def test_report_endpoint(api_client, manager_user, regular_user, project)
#
# response = api_client.get(f'{url}?project_id={project.id}&start_date=2023-01-01&end_date=2023-12-31')
