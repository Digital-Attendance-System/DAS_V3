from django.urls import path
from . import views


urlpatterns = [
    path('auth/login/', views.LoginView.as_view(), name='login'),
    path('auth/logout/', views.LogoutView.as_view(), name='logout'),
   # path('auth/token/refresh/',views.TokenRefreshView.as_view(), name='token_refresh'),
]