from django.urls import path, include
from django.contrib.auth.views import LoginView, LogoutView
from . import views

app_name = 'users'

urlpatterns = [
    path('login/', LoginView.as_view(
        template_name = 'users/login.html',
        redirect_authenticated_user=True
        ), name='login'),
    path('signup/', views.SingupView.as_view(), name='signup'),
    path('logout/', LogoutView.as_view(), name='logout'),
]