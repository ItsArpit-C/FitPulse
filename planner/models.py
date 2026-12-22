from django.db import models
from nutrition.models import Food 


class MealPlan(models.Model):

    GOAL_CHOICES = [
        ('bulk', 'Bulk'),
        ('cut', 'Cut'),
    ]

    name = models.CharField(
        max_length=150
    )

    goal = models.CharField(
        max_length=10,
        choices=GOAL_CHOICES
    )

    description = models.TextField(
        blank=True
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    @property
    def total_nutrients(self):

        totals = {
            'calories': 0,
            'protein': 0,
            'carbohydrates': 0,
            'fat': 0,
        }

        for meal in self.meals.all():

            totals['calories'] += meal.total_calories
            totals['protein'] += meal.total_protein
            totals['carbohydrates'] += meal.total_carbohydrates
            totals['fat'] += meal.total_fat

        return {
            key: round(value, 2)
            for key, value in totals.items()
        }

    def __str__(self):
        return f"{self.name} ({self.get_goal_display()})"


class Meal(models.Model):

    MEAL_TYPE_CHOICES = [
        ('breakfast', 'Breakfast'),
        ('lunch', 'Lunch'),
        ('dinner', 'Dinner'),
        ('snack', 'Snack'),
    ]

    meal_plan = models.ForeignKey(
        MealPlan,
        on_delete=models.CASCADE,
        related_name='meals'
    )

    name = models.CharField(
        max_length=100
    )

    meal_type = models.CharField(
        max_length=20,
        choices=MEAL_TYPE_CHOICES
    )

    order = models.PositiveIntegerField(
        default=1
    )

    def __str__(self):
        return f"{self.name} - {self.meal_plan.name}"

    @property
    def total_calories(self):
        return sum(
            item.nutrients['calories']
            for item in self.items.all()
        )

    @property
    def total_protein(self):
        return sum(
            item.nutrients['protein']
            for item in self.items.all()
        )

    @property
    def total_carbohydrates(self):
        return sum(
            item.nutrients['carbohydrates']
            for item in self.items.all()
        )

    @property
    def total_fat(self):
        return sum(
            item.nutrients['fat']
            for item in self.items.all()
        )


from nutrition.models import Food


class MealItem(models.Model):

    meal = models.ForeignKey(
        Meal,
        on_delete=models.CASCADE,
        related_name='items'
    )

    food = models.ForeignKey(
        Food,
        on_delete=models.PROTECT
    )

    quantity_grams = models.DecimalField(
        max_digits=7,
        decimal_places=2
    )

    def __str__(self):
        return f"{self.food.name} - {self.quantity_grams}g"

    @property
    def nutrients(self):

        return self.food.nutrients_for(
            float(self.quantity_grams)
        )