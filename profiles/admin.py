from django.contrib import admin
from .models import Profile, WeightLog


# Register your models here.
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'age',
        'gender',
        'height',
        'weight',
        'goal',
    )

    list_filter = (
        'gender',
        'goal',
    )

    search_fields = (
        'user__username',
    )

    filter_horizontal = (
        'preferred_foods',
    )


@admin.register(WeightLog)
class WeightLogAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'weight',
        'date',
        'created_at',
    )

    list_filter = (
        'date',
    )

    search_fields = (
        'user__username',
    )