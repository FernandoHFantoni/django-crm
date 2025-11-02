from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('customers/', views.customer_list, name='customer_list'),
    path('customers/<int:pk>/', views.customer_detail, name='customer_detail'),
    path('leads/', views.lead_list, name='lead_list'),
    path('leads/<int:pk>/', views.lead_detail, name='lead_detail'),
    path('deals/', views.deal_list, name='deal_list'),
    path('deals/<int:pk>/', views.deal_detail, name='deal_detail'),
    path('activities/', views.activity_list, name='activity_list'),
]
