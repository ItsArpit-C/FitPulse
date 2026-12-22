from django.contrib import admin

from .models import (
    Exercise,
    WorkoutPlan,
    WorkoutExercise
)


class WorkoutExerciseInline(admin.TabularInline):

    model = WorkoutExercise

    extra = 1


@admin.register(Exercise)
class ExerciseAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'muscle_group',
        'equipment',
        'is_active',
    )

    list_filter = (
        'muscle_group',
        'is_active',
    )

    search_fields = (
        'name',
    )


@admin.register(WorkoutPlan)
class WorkoutPlanAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'goal',
        'days_per_week',
        'is_active',
    )

    list_filter = (
        'goal',
        'days_per_week',
        'is_active',
    )

    inlines = [
        WorkoutExerciseInline,
    ]