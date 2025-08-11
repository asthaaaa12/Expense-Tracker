from django.urls import path
from . import views

urlpatterns = [
    #  e.g., http://127.0.0.1:8000/
    path('', views.expense_list, name='expense_list'),
    
    #  e.g., http://127.0.0.1:8000/add/
    path('add/', views.add_expense, name='add_expense'),
    
    # e.g., http://127.0.0.1:8000/edit/5/
    path('edit/<int:id>/', views.edit_expense, name='edit_expense'),
    
    # e.g., http://127.0.0.1:8000/delete/5/
    path('delete/<int:id>/', views.delete_expense, name='delete_expense'),
]
