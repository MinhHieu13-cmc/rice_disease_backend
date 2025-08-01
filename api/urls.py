from django.urls import path
from . import views
from du_doan import views as du_doan_views
urlpatterns = [
    path('du_doan_benh/', views.du_doan_benh),
    path('lay_thong_tin_benh/', views.lay_thong_tin_benh),
    path('api/du_doan_anh/', du_doan_views.du_doan_anh),

    # Authentication endpoints
    path('auth/register/', views.register, name='register'),
    path('auth/login/', views.login, name='login'),
    path('auth/profile/', views.user_profile, name='user_profile'),

    # Prediction history endpoints
    path('prediction-history/', views.prediction_history, name='prediction_history'),
    path('prediction-history/<int:prediction_id>/', views.delete_prediction, name='delete_prediction'),
]
