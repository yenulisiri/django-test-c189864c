from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculation
from .serializers import CalculationSerializer

class CalculationAPIView(APIView):
    """
    API endpoint that allows calculations to be created, retrieved, updated, and deleted.
    """

    def get(self, request, pk=None):
        """
        Retrieve all calculations or a single calculation by primary key.
        """
        if pk:
            try:
                calculation = Calculation.objects.get(pk=pk)
            except Calculation.DoesNotExist:
                return Response({"error": "Calculation not found."}, status=status.HTTP_404_NOT_FOUND)
            serializer = CalculationSerializer(calculation)
            return Response(serializer.data)
        else:
            calculations = Calculation.objects.all()
            serializer = CalculationSerializer(calculations, many=True)
            return Response(serializer.data)

    def post(self, request):
        """
        Create a new calculation.
        """
        serializer = CalculationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        """
        Update an existing calculation.
        """
        try:
            calculation = Calculation.objects.get(pk=pk)
        except Calculation.DoesNotExist:
            return Response({"error": "Calculation not found."}, status=status.HTTP_404_NOT_FOUND)

        serializer = CalculationSerializer(calculation, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        """
        Delete an existing calculation.
        """
        try:
            calculation = Calculation.objects.get(pk=pk)
        except Calculation.DoesNotExist:
            return Response({"error": "Calculation not found."}, status=status.HTTP_404_NOT_FOUND)

        calculation.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)