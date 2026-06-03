from django.urls import include, path
from django.contrib.auth import views as auth_views
from reg import views


app_name = 'reg'
urlpatterns = [
    path('register/', views.register , name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='register/login.html'), name='login'),
    path('logout/', views.logout_view , name= 'logout'),
    path('register/', views.register, name='register'),
         
]