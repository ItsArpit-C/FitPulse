from django.contrib import admin

from .models import MealPlan, Meal, MealItem


class MealItemInline(admin.TabularInline):

    model = MealItem

    extra = 1


@admin.register(Meal)
class MealAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'meal_plan',
        'meal_type',
        'order',
    )

    list_filter = (
        'meal_type',
        'meal_plan',
    )

    inlines = [
        MealItemInline,
    ]


@admin.register(MealPlan)
class MealPlanAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'goal',
        'is_active',
    )

    list_filter = (
        'goal',
        'is_active',
    )