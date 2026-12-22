import requests

from django.conf import settings
from django.core.management.base import BaseCommand

from nutrition.models import Food, FoodCategory


class Command(BaseCommand):

    help = "Import nutrition data from USDA FoodData Central"

    def handle(self, *args, **kwargs):

        api_key = settings.USDA_API_KEY

        if not api_key:

            self.stdout.write(
                self.style.ERROR(
                    "USDA API key is missing from .env"
                )
            )

            return


        # Foods we want to import
        search_terms = [
            "Oats",
            "Banana",
            "Apple",
            "Peanuts",
            "Lentils",
            "Rice",
            "Milk",
        ]


        # Create a default category
        category, created = FoodCategory.objects.get_or_create(
            name="USDA Imported"
        )


        for search_term in search_terms:

            self.stdout.write(
                f"Searching USDA for: {search_term}"
            )


            url = "https://api.nal.usda.gov/fdc/v1/foods/search"


            params = {
                "api_key": api_key,
                "query": search_term,
                "pageSize": 5,
            }


            try:

                response = requests.get(
                    url,
                    params=params,
                    timeout=20
                )

                response.raise_for_status()

                data = response.json()


            except requests.RequestException as error:

                self.stderr.write(
                    self.style.ERROR(
                        f"Failed to fetch {search_term}: {error}"
                    )
                )

                continue


            foods = data.get("foods", [])


            if not foods:

                self.stdout.write(
                    f"No results for {search_term}"
                )

                continue


            # Pick first result for initial prototype
            food_data = foods[0]


            nutrients = {}


            for nutrient in food_data.get(
                "foodNutrients", []
            ):

                name = nutrient.get("nutrientName")

                value = nutrient.get("value", 0)


                if name:

                    nutrients[name.lower()] = value


            # Extract nutrient values
            calories = nutrients.get(
                "energy", 0
            )

            protein = nutrients.get(
                "protein", 0
            )

            carbohydrates = nutrients.get(
                "carbohydrate, by difference", 0
            )

            fat = nutrients.get(
                "total lipid (fat)", 0
            )

            fiber = nutrients.get(
                "fiber, total dietary", 0
            )


            # Get food name
            food_name = food_data.get(
                "description",
                search_term
            )


            # Save food in local database
            Food.objects.update_or_create(

                name=food_name,

                defaults={

                    "category": category,

                    "calories": calories,

                    "protein": protein,

                    "carbohydrates": carbohydrates,

                    "fat": fat,

                    "fiber": fiber,

                    "source": "USDA",

                    "source_reference": str(
                        food_data.get("fdcId", "")
                    ),

                    "is_vegetarian": True,

                    "is_active": True,

                }

            )


            self.stdout.write(
                self.style.SUCCESS(
                    f"Imported: {food_name}"
                )
            )


        self.stdout.write(
            self.style.SUCCESS(
                "USDA import finished."
            )
        )