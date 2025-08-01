from django.urls import path
from . import views

urlpatterns = [
    path('du_doan_anh/', views.du_doan_anh),
]
