from django.urls import path
from django.contrib.auth import views as auth_views
from .views import register_user

urlpatterns = [
    path('register/', register_user, name='register_user'),
    path('login/', auth_views.LoginView.as_view(template_name='users/login.html'), name='login_user'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout_user'),
]