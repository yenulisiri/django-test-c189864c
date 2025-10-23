from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation
import json

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)
        self.list_url = reverse('calculation-list')

    def test_calculation_list_get(self):
        """Test GET request to retrieve all calculations."""
        Calculation.objects.create(num1=10.0, num2=5.0, operation='add', result=15.0)
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_calculation_detail_get(self):
        """Test GET request to retrieve a single calculation by primary key."""
        calculation = Calculation.objects.create(num1=10.0, num2=5.0, operation='add', result=15.0)
        detail_url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        response = self.client.get(detail_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['num1'], 10.0)

    def test_calculation_create_post_add(self):
        """Test POST request to create a new calculation (addition)."""
        data = {'num1': 1.5, 'num2': 2.5, 'operation': 'add'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['num1'], 1.5)
        self.assertEqual(response.data['num2'], 2.5)
        self.assertEqual(response.data['operation'], 'add')
        self.assertEqual(response.data['result'], 4.0)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, 1.5)

    def test_calculation_create_post_large_numbers(self):
        """Test POST request to create a calculation with large numbers."""
        data = {'num1': -999999999.999, 'num2': 1000000000.0, 'operation': 'add'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertAlmostEqual(response.data['result'], 0.001000001)
        self.assertEqual(Calculation.objects.count(), 1)

    def test_calculation_create_post_invalid_input(self):
        """Test POST request with invalid input."""
        data = {'num1': 'abc', 'num2': 2.5, 'operation': 'add'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_calculation_create_post_missing_input(self):
        """Test POST request with missing input."""
        data = {'num1': 1.5, 'operation': 'add'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_calculation_update_put(self):
        """Test PUT request to update an existing calculation."""
        calculation = Calculation.objects.create(num1=10.0, num2=5.0, operation='add', result=15.0)
        detail_url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        data = {'num1': 20.0, 'num2': 10.0, 'operation': 'subtract'}
        response = self.client.put(detail_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['num1'], 20.0)
        self.assertEqual(response.data['num2'], 10.0)
        self.assertEqual(response.data['operation'], 'subtract')
        self.assertEqual(response.data['result'], 10.0)
        calculation.refresh_from_db()
        self.assertEqual(calculation.num1, 20.0)

    def test_calculation_delete(self):
        """Test DELETE request to delete an existing calculation."""
        calculation = Calculation.objects.create(num1=10.0, num2=5.0, operation='add', result=15.0)
        detail_url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        response = self.client.delete(detail_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_calculation_create_post_subtract(self):
        data = {'num1': 10.5, 'num2': 5.2, 'operation': 'subtract'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 5.3)

    def test_calculation_create_post_negative_subtract(self):
        data = {'num1': 7.8, 'num2': -2.1, 'operation': 'subtract'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 9.9)

    def test_calculation_create_post_multiply(self):
        data = {'num1': 2.5, 'num2': 4.0, 'operation': 'multiply'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 10.0)

    def test_calculation_create_post_negative_multiply(self):
        data = {'num1': 2.5, 'num2': -4.0, 'operation': 'multiply'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -10.0)

    def test_calculation_create_post_divide(self):
        data = {'num1': 10.0, 'num2': 2.0, 'operation': 'divide'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 5.0)

    def test_calculation_create_post_negative_divide(self):
        data = {'num1': -10.0, 'num2': 2.0, 'operation': 'divide'}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -5.0)