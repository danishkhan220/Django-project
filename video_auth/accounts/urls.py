from django.urls import path, reverse_lazy
from django.contrib.auth import views as auth_views
from . import views
 
app_name = 'accounts'
 
urlpatterns = [
   # URL for user registration page
   path('register/', views.register, name='register'),
 
   # URL for login page (using Django's built-in LoginView)
   path('login/', auth_views.LoginView.as_view(
       template_name='accounts/login.html'  # our custom login template
   ), name='login'),
 
   # URL for logout (use Django's built-in LogoutView)
   path('logout/', auth_views.LogoutView.as_view(
       next_page=reverse_lazy('videos:home')
   ), name='logout'),
]