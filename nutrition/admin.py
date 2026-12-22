from django.contrib import admin
from .models import Food, FoodCategory, FoodLog


@admin.register(FoodCategory)
class FoodCategoryAdmin(admin.ModelAdmin):

    list_display = (
        'name',
    )

    search_fields = (
        'name',
    )


@admin.register(Food)
class FoodAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'category',
        'calories',
        'protein',
        'carbohydrates',
        'fat',
        'source',
        'is_vegetarian',
        'is_active',
    )

    list_filter = (
        'category',
        'source',
        'is_vegetarian',
        'is_active',
    )

    search_fields = (
        'name',
    )


@admin.register(FoodLog)
class FoodLogAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'food',
        'quantity_grams',
        'meal_type',
        'date',
        'created_at',
    )

    list_filter = (
        'meal_type',
        'date',
    )

    search_fields = (
        'user__username',
        'food__name',
    )