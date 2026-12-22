from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone

from nutrition.models import FoodLog
from profiles.models import WeightLog
from profiles.forms import WeightLogForm


@login_required
def analytics_view(request):

    today = timezone.localdate()


    # ================= WEIGHT FORM =================

    if request.method == 'POST':

        form = WeightLogForm(request.POST)

        if form.is_valid():

            weight_log = form.save(commit=False)

            weight_log.user = request.user

            weight_log.save()

            # Update latest weight in profile
            profile = request.user.profile

            profile.weight = weight_log.weight

            profile.save()

            return redirect('analytics')


    else:

        form = WeightLogForm()


    # ================= FOOD DATA =================

    food_logs = FoodLog.objects.filter(
        user=request.user,
        date=today
    ).select_related('food')


    totals = {
        'calories': 0,
        'protein': 0,
        'carbs': 0,
        'fat': 0,
        'fiber': 0,
    }


    for log in food_logs:

        nutrients = log.nutrients

        for nutrient in totals:

            totals[nutrient] += nutrients.get(
                nutrient, 0
            )


    # ================= WEIGHT HISTORY =================

    weight_logs = WeightLog.objects.filter(
        user=request.user
    ).order_by('date', 'created_at')


    weight_dates = []

    weight_values = []


    for log in weight_logs:

        weight_dates.append(
            log.date.strftime('%d %b')
        )

        weight_values.append(
            float(log.weight)
        )


    # ================= CONTEXT =================

    context = {

        'form': form,

        'totals': totals,

        'weight_logs': weight_logs,

        'weight_dates': weight_dates,

        'weight_values': weight_values,

    }


    return render(
        request,
        'dashboard/analytics.html',
        context
    )