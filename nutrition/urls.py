from django.urls import path
from . import views

urlpatterns = [

    path(
        'search/',
        views.food_search,
        name='food_search'
    ),

    path(
        'log/',
        views.food_log_view,
        name='food_log'
    ),

    path(
        'usda-search/',
        views.usda_search,
        name='usda_search'
    ),

    path(
        'usda-log/',
        views.usda_log_food,
        name='usda_log_food'
    ),

]