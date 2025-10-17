from django.urls import path
from .views import BudgetCalculatorView, index

urlpatterns = [
    path('', index, name='home'),
    path('calculate/', BudgetCalculatorView.as_view(), name='budget-calculate'),
]
