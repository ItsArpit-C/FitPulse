from django.http import JsonResponse
from django.db.models import Q
from django.views.decorators.http import require_GET

from .models import Food, FoodCategory, FoodLog

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone

from .forms import FoodLogForm
from .models import FoodLog


@require_GET
def food_search(request):
    query = request.GET.get('q', '').strip()
    preferred_only = request.GET.get('preferred', 'false') == 'true'

    if len(query) < 2:
        return JsonResponse({'foods': []})

    foods = Food.objects.filter(
        is_active=True,
        is_vegetarian=True
    ).filter(
        Q(name__icontains=query) |
        Q(category__name__icontains=query)
    ).select_related('category')

    if preferred_only and request.user.is_authenticated:
        foods = foods.filter(
            preferred_by=request.user.profile
        )

    foods = foods.distinct()[:10]

    results = []

    for food in foods:
        results.append({
            'id': food.id,
            'name': food.name,
            'category': food.category.name,
            'calories': float(food.calories),
            'protein': float(food.protein),
            'carbs': float(food.carbohydrates),
            'fat': float(food.fat),
            'fiber': float(food.fiber),
        })

    return JsonResponse({'foods': results})



@login_required
def food_log_view(request):

    if request.method == 'POST':

        form = FoodLogForm(request.POST)

        if form.is_valid():

            food_log = form.save(commit=False)

            # Attach the current logged-in user
            food_log.user = request.user

            food_log.save()

            return redirect('food_log')

    else:

        form = FoodLogForm()


    # Get today's food entries for this user
    today = timezone.localdate()

    food_logs = FoodLog.objects.filter(
        user=request.user,
        date=today
    ).select_related('food').order_by('-created_at')


    # Calculate daily totals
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


    context = {
        'form': form,
        'food_logs': food_logs,
        'totals': totals,
    }

    return render(
        request,
        'nutrition/food_log.html',
        context
    )


import logging
import requests

from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.http import require_GET


logger = logging.getLogger(__name__)


@login_required
@require_GET
def usda_search(request):

    query = request.GET.get('q', '').strip()

    if len(query) < 2:
        return JsonResponse({
            'foods': []
        })


    api_key = settings.USDA_API_KEY

    if not api_key:
        return JsonResponse({
            'error': 'USDA API key is not configured.'
        }, status=500)


    url = 'https://api.nal.usda.gov/fdc/v1/foods/search'

    params = {
        'api_key': api_key,
        'query': query,
        'pageSize': 10,
    }


    try:

        response = requests.get(
            url,
            params=params,
            timeout=15
        )

        response.raise_for_status()

        data = response.json()


    except requests.RequestException as exc:
        upstream_status = getattr(
            getattr(exc, 'response', None),
            'status_code',
            None
        )
        logger.warning(
            'USDA search request failed: %s (upstream_status=%s)',
            type(exc).__name__,
            upstream_status
        )

        return JsonResponse({
            'error': 'Unable to connect to USDA.'
        }, status=503)


    results = []


    for food in data.get('foods', []):

        nutrients = {}

        for nutrient in food.get('foodNutrients', []):

            name = nutrient.get('nutrientName', '').lower()

            value = nutrient.get('value', 0)


            if name == 'energy':
                nutrients['calories'] = value

            elif name == 'protein':
                nutrients['protein'] = value

            elif name == 'carbohydrate, by difference':
                nutrients['carbs'] = value

            elif name == 'total lipid (fat)':
                nutrients['fat'] = value

            elif name == 'fiber, total dietary':
                nutrients['fiber'] = value


        results.append({

            'fdc_id': food.get('fdcId'),

            'name': food.get('description'),

            'data_type': food.get('dataType'),

            'brand': food.get('brandOwner'),

            'calories': nutrients.get('calories', 0),

            'protein': nutrients.get('protein', 0),

            'carbs': nutrients.get('carbs', 0),

            'fat': nutrients.get('fat', 0),

            'fiber': nutrients.get('fiber', 0),

        })


    return JsonResponse({
        'foods': results
    })



@login_required
def usda_log_food(request):

    if request.method != 'POST':
        return JsonResponse({
            'error': 'POST request required'
        }, status=405)

    import json

    try:
        body = json.loads(request.body)

        fdc_id = body.get('fdc_id')
        quantity = float(body.get('quantity_grams', 0))
        meal_type = body.get('meal_type')

    except (ValueError, TypeError, json.JSONDecodeError):

        return JsonResponse({
            'error': 'Invalid request data'
        }, status=400)


    if quantity <= 0 or quantity > 5000:

        return JsonResponse({
            'error': 'Quantity must be between 1 and 5000 grams'
        }, status=400)


    valid_meals = [
        'breakfast',
        'lunch',
        'dinner',
        'snack'
    ]

    if meal_type not in valid_meals:

        return JsonResponse({
            'error': 'Invalid meal type'
        }, status=400)


    api_key = settings.USDA_API_KEY

    url = (
        f'https://api.nal.usda.gov/fdc/v1/food/'
        f'{fdc_id}'
    )

    try:

        response = requests.get(
            url,
            params={'api_key': api_key},
            timeout=15
        )

        response.raise_for_status()

        food_data = response.json()

    except requests.RequestException:

        return JsonResponse({
            'error': 'Unable to fetch USDA food details'
        }, status=503)


    # Extract official nutrients by USDA nutrient IDs
    nutrients = {}

    nutrient_map = {
        1008: 'calories',
        1003: 'protein',
        1005: 'carbs',
        1004: 'fat',
        1079: 'fiber',
    }

    for item in food_data.get('foodNutrients', []):

        nutrient = item.get('nutrient', {})

        nutrient_id = nutrient.get('id')

        amount = item.get('amount', 0)

        if nutrient_id in nutrient_map:

            nutrients[nutrient_map[nutrient_id]] = amount


    # USDA nutrition values are generally per 100g
    food_name = food_data.get('description', 'Unknown Food')

    category, _ = FoodCategory.objects.get_or_create(
        name='USDA Imported'
    )


    food, created = Food.objects.update_or_create(

        name=food_name,

        defaults={

            'category': category,

            'calories': nutrients.get('calories', 0),

            'protein': nutrients.get('protein', 0),

            'carbohydrates': nutrients.get('carbs', 0),

            'fat': nutrients.get('fat', 0),

            'fiber': nutrients.get('fiber', 0),

            'source': 'USDA',

            'source_reference': str(fdc_id),

            'is_vegetarian': True,

            'is_active': True,

        }

    )


    # Save the actual user's food log
    food_log = FoodLog.objects.create(

        user=request.user,

        food=food,

        quantity_grams=quantity,

        meal_type=meal_type,

    )


    return JsonResponse({

        'success': True,

        'message': f'{food_name} added to your food log!',

        'food': food_name,

        'quantity': quantity,

        'nutrients': food_log.nutrients,

    })