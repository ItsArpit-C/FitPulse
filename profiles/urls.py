from django.urls import path
from . import views

urlpatterns = [
    path(
        'profile/setup/',
        views.profile_setup_view,
        name='profile_setup'
    ),
]