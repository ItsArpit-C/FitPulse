from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from planner.models import MealPlan
from workouts.models import WorkoutPlan


@login_required
def dashboard_view(request):

    if not hasattr(request.user, 'profile'):
        return redirect('profile_setup')

    profile = request.user.profile

    meal_plan = MealPlan.objects.filter(
        goal=profile.goal,
        is_active=True
    ).first()

    workout_plan = WorkoutPlan.objects.filter(
        goal=profile.goal,
        is_active=True
    ).first()

    return render(
        request,
        'dashboard/home.html',
        {
            'profile': profile,
            'meal_plan': meal_plan,
            'workout_plan': workout_plan,
        }
    )