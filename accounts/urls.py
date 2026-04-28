from django.urls import path 
from django.contrib.auth.views import LogoutView
from .views import *

app_name = 'accounts'
urlpatterns = [
    path('login',login_view,name='login'),
    path('register',Register , name='account-register'),
    path('dashboard/', dashboard, name='contact'),
    path('logout',Logout, name='logout'),
    ]
   