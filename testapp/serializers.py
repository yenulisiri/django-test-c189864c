from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation

class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = ['id', 'num1', 'num2', 'operation', 'result']
        read_only_fields = ['result']

    def validate_operation(self, value):
        valid_operations = ['add', 'subtract', 'multiply', 'divide']
        if value not in valid_operations:
            raise serializers.ValidationError("Invalid operation. Allowed operations are: add, subtract, multiply, divide")
        return value

    def create(self, validated_data):
        num1 = validated_data['num1']
        num2 = validated_data['num2']
        operation = validated_data['operation']

        if operation == 'add':
            result = num1 + num2
        elif operation == 'subtract':
            result = num1 - num2
        elif operation == 'multiply':
            result = num1 * num2
        elif operation == 'divide':
            if num2 == 0:
                raise serializers.ValidationError("Division by zero is not allowed.")
            result = num1 / num2
        else:
            raise serializers.ValidationError("Invalid operation.")

        validated_data['result'] = result
        return super().create(validated_data)