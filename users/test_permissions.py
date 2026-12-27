from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

User = get_user_model()


class UserPermissionTest(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(email="user@example.com", password="Testpass123")
        self.staff = User.objects.create_user(email="staff@example.com", password="Testpass123", is_staff=True)

    def test_user_list_is_staff_only(self):
        url = reverse("users-list")
        self.assertEqual(self.client.get(url).status_code, status.HTTP_401_UNAUTHORIZED)
        self.client.force_authenticate(user=self.user)
        self.assertEqual(self.client.get(url).status_code, status.HTTP_403_FORBIDDEN)
        self.client.force_authenticate(user=self.staff)
        self.assertEqual(self.client.get(url).status_code, status.HTTP_200_OK)

    def test_register_is_public_but_create_only(self):
        url = reverse("register-list")
        data = {"email": "new@example.com", "password": "Kj7mWq2pX", "is_staff": True}
        self.assertEqual(self.client.post(url, data).status_code, status.HTTP_201_CREATED)
        self.assertFalse(User.objects.get(email="new@example.com").is_staff)
        self.assertEqual(self.client.get(url).status_code, status.HTTP_405_METHOD_NOT_ALLOWED)
        self.assertEqual(self.client.delete(f"{url}{self.user.pk}/").status_code, status.HTTP_404_NOT_FOUND)

    def test_register_rejects_weak_password(self):
        response = self.client.post(reverse("register-list"), {"email": "weak@example.com", "password": "123"})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_login_returns_working_token(self):
        response = self.client.post(reverse("login-list"), {"email": "user@example.com", "password": "Testpass123"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.client.credentials(HTTP_AUTHORIZATION="Bearer " + response.data["access"])
        self.assertEqual(self.client.get(reverse("course-list")).status_code, status.HTTP_200_OK)
