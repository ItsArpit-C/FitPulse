from django.urls import path
from . import views
from .analytics_views import analytics_view

urlpatterns = [
    path('dashboard/', views.dashboard_view, name='dashboard'),

    path(
        'analytics/',
        analytics_view,
        name='analytics'
    ),
]