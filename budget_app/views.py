from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import BudgetSerializer

def index(request):
    return render(request, 'index.html')

class BudgetCalculatorView(APIView):
    def post(self, request):
        serializer = BudgetSerializer(data=request.data)
        if serializer.is_valid():
            income = serializer.validated_data['income']
            expenses = serializer.validated_data['expenses']
            total_expenses = sum(expenses)
            balance = income - total_expenses
            savings_percentage = (balance / income * 100) if income != 0 else 0

            data = {
                "income": income,
                "expenses": expenses,
                "total_expenses": total_expenses,
                "balance": balance,
                "savings_percentage": round(savings_percentage, 2)
            }
            return Response(data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
