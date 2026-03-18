from django.urls import path
from . import views

urlpatterns = [
    path('', views.pipeline, name='pipeline'),
    path('contacts/', views.contact_list, name='contact_list'),
    path('leads/<int:pk>/', views.lead_detail, name='lead_detail'),
]
