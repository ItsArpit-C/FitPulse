from django.urls import path 
from . import views 
from django.contrib.auth import logout 
from django.shortcuts import redirect 

def logout_view(request):
    if request.method == 'POST':
        logout(request) 

    return redirect('dashboard') 

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', logout_view, name='logout'),
]