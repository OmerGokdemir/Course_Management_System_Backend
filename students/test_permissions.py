from datetime import date

from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from students.models import Student

User = get_user_model()


class PermissionTest(APITestCase):

    def setUp(self):
        self.staff = User.objects.create_user(email="staff@email.com", password="Staffpass123", is_staff=True)
        self.user = User.objects.create_user(email="student@email.com", password="Studentpass123")
        self.other = User.objects.create_user(email="other@email.com", password="Otherpass123")
        self.student = Student.objects.create(user=self.user, birth_date=date(2008, 6, 1))
        self.other_student = Student.objects.create(user=self.other, birth_date=date(2008, 7, 1))

    def test_anonymous_is_rejected(self):
        for name in ("teacher-list", "course-list", "student-list"):
            with self.subTest(name=name):
                self.assertEqual(self.client.get(reverse(name)).status_code, status.HTTP_401_UNAUTHORIZED)
                self.assertEqual(self.client.post(reverse(name), {}).status_code, status.HTTP_401_UNAUTHORIZED)

    def test_regular_user_cannot_write(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.post(reverse("course-list"), {"name": "Calculus", "code": "MATH101"})
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        response = self.client.patch(reverse("student-detail", args=[self.student.pk]), {"note": 5})
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_staff_can_write(self):
        self.client.force_authenticate(user=self.staff)
        response = self.client.post(reverse("course-list"), {"name": "Calculus", "code": "MATH101"})
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_student_sees_only_own_record(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.get(reverse("student-list"))
        self.assertEqual([row["id"] for row in response.data], [self.student.pk])
        response = self.client.get(reverse("student-detail", args=[self.other_student.pk]))
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
