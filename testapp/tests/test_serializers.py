from django.test import TestCase
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_calculation_serializer_valid_data(self):
        """Test serializer with valid data."""
        data = {
            'num1': 1.5,
            'num2': 2.5,
            'operation': 'add'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.num1, 1.5)
        self.assertEqual(calculation.num2, 2.5)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 4.0)

    def test_calculation_serializer_large_numbers(self):
        """Test serializer with large positive and negative numbers."""
        data = {
            'num1': -999999999.999,
            'num2': 1000000000.0,
            'operation': 'add'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.num1, -999999999.999)
        self.assertEqual(calculation.num2, 1000000000.0)
        self.assertEqual(calculation.operation, 'add')
        self.assertAlmostEqual(calculation.result, 0.001000001)

    def test_calculation_serializer_invalid_operation(self):
        """Test serializer with invalid operation."""
        data = {
            'num1': 1.5,
            'num2': 2.5,
            'operation': 'invalid'
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('operation', serializer.errors)

    def test_calculation_serializer_division_by_zero(self):
        """Test serializer with division by zero."""
        data = {
            'num1': 1.5,
            'num2': 0.0,
            'operation': 'divide'
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)

    def test_calculation_serializer_invalid_data_type(self):
        """Test serializer with invalid data type."""
        data = {
            'num1': 'abc',
            'num2': 2.5,
            'operation': 'add'
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('num1', serializer.errors)

    def test_calculation_serializer_valid_subtraction(self):
        data = {
            'num1': 10.5,
            'num2': 5.2,
            'operation': 'subtract'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.result, 5.3)

    def test_calculation_serializer_negative_subtraction(self):
        data = {
            'num1': 7.8,
            'num2': -2.1,
            'operation': 'subtract'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.result, 9.9)

    def test_calculation_serializer_valid_multiplication(self):
        data = {
            'num1': 2.5,
            'num2': 4.0,
            'operation': 'multiply'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.result, 10.0)

    def test_calculation_serializer_negative_multiplication(self):
        data = {
            'num1': 2.5,
            'num2': -4.0,
            'operation': 'multiply'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.result, -10.0)

    def test_calculation_serializer_valid_division(self):
        data = {
            'num1': 10.0,
            'num2': 2.0,
            'operation': 'divide'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.result, 5.0)

    def test_calculation_serializer_negative_division(self):
        data = {
            'num1': -10.0,
            'num2': 2.0,
            'operation': 'divide'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.result, -5.0)