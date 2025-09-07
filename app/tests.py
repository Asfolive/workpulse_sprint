from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from django.contrib.auth.models import User   # <- corrigido

class AuthTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username="teste", password="senha123")

    def test_login_jwt(self):
        url = reverse('token_obtain_pair')
        response = self.client.post(url, {'username': 'teste', 'password': 'senha123'}, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
