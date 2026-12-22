from django.core.management.base import BaseCommand

from planner.models import MealPlan, Meal, MealItem
from nutrition.models import Food


class Command(BaseCommand):

    help = "Create predefined Bulk and Cut meal plans"

    PLANS = {

        "bulk": {
            "name": "FitPulse Bulk Plan",
            "description": "Predefined meal plan for the bulk goal.",
            "meals": [
                {
                    "name": "Oats Breakfast",
                    "type": "breakfast",
                    "items": {
                        "Oats": 60,
                        "Milk": 250,
                        "Banana": 100,
                        "Peanuts": 15,
                    },
                },
                {
                    "name": "Rice and Dal Lunch",
                    "type": "lunch",
                    "items": {
                        "Rice": 200,
                        "Lentils": 150,
                        "Curd": 100,
                    },
                },
                {
                    "name": "Evening Snack",
                    "type": "snack",
                    "items": {
                        "Banana": 100,
                        "Milk": 200,
                    },
                },
                {
                    "name": "Paneer Dinner",
                    "type": "dinner",
                    "items": {
                        "Whole Wheat Roti": 120,
                        "Paneer": 100,
                        "Curd": 100,
                    },
                },
            ],
        },

        "cut": {
            "name": "FitPulse Cut Plan",
            "description": "Predefined meal plan for the cut goal.",
            "meals": [
                {
                    "name": "Light Oats Breakfast",
                    "type": "breakfast",
                    "items": {
                        "Oats": 40,
                        "Milk": 150,
                        "Banana": 80,
                    },
                },
                {
                    "name": "Chickpea Lunch",
                    "type": "lunch",
                    "items": {
                        "Chickpeas": 150,
                        "Curd": 100,
                        "Whole Wheat Roti": 60,
                    },
                },
                {
                    "name": "Fruit Snack",
                    "type": "snack",
                    "items": {
                        "Apple": 150,
                        "Curd": 100,
                    },
                },
                {
                    "name": "Lentil Dinner",
                    "type": "dinner",
                    "items": {
                        "Lentils": 200,
                        "Whole Wheat Roti": 60,
                        "Paneer": 75,
                    },
                },
            ],
        },
    }

    def handle(self, *args, **kwargs):

        for goal, plan_data in self.PLANS.items():

            plan, _ = MealPlan.objects.update_or_create(
                goal=goal,
                name=plan_data["name"],
                defaults={
                    "description": plan_data["description"],
                    "is_active": True,
                },
            )

            for index, meal_data in enumerate(
                plan_data["meals"],
                start=1
            ):

                meal, _ = Meal.objects.update_or_create(
                    meal_plan=plan,
                    name=meal_data["name"],
                    defaults={
                        "meal_type": meal_data["type"],
                        "order": index,
                    },
                )

                for food_name, grams in meal_data["items"].items():

                    food = Food.objects.get(name=food_name)

                    MealItem.objects.update_or_create(
                        meal=meal,
                        food=food,
                        defaults={
                            "quantity_grams": grams,
                        },
                    )

        self.stdout.write(
            self.style.SUCCESS(
                "Bulk and Cut plans successfully created!"
            )
        )