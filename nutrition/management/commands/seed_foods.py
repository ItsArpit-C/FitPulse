from django.core.management.base import BaseCommand

from nutrition.models import Food, FoodCategory


class Command(BaseCommand):

    help = "Populate FitPulse with sample foods"

    def handle(self, *args, **kwargs):

        foods_data = {

            "Grains": [
                {
                    "name": "Oats",
                    "calories": 389,
                    "protein": 16.9,
                    "carbohydrates": 66.3,
                    "fat": 6.9,
                    "fiber": 10.6,
                },
                {
                    "name": "Rice",
                    "calories": 130,
                    "protein": 2.7,
                    "carbohydrates": 28,
                    "fat": 0.3,
                    "fiber": 0.4,
                },
                {
                    "name": "Whole Wheat Roti",
                    "calories": 297,
                    "protein": 11.0,
                    "carbohydrates": 55.0,
                    "fat": 2.5,
                    "fiber": 10.7,
                },
            ],

            "Dairy": [
                {
                    "name": "Milk",
                    "calories": 61,
                    "protein": 3.2,
                    "carbohydrates": 4.8,
                    "fat": 3.3,
                    "fiber": 0,
                },
                {
                    "name": "Paneer",
                    "calories": 265,
                    "protein": 18.3,
                    "carbohydrates": 1.2,
                    "fat": 20.8,
                    "fiber": 0,
                },
                {
                    "name": "Curd",
                    "calories": 61,
                    "protein": 3.5,
                    "carbohydrates": 4.7,
                    "fat": 3.3,
                    "fiber": 0,
                },
            ],

            "Fruits": [
                {
                    "name": "Banana",
                    "calories": 89,
                    "protein": 1.1,
                    "carbohydrates": 22.8,
                    "fat": 0.3,
                    "fiber": 2.6,
                },
                {
                    "name": "Apple",
                    "calories": 52,
                    "protein": 0.3,
                    "carbohydrates": 13.8,
                    "fat": 0.2,
                    "fiber": 2.4,
                },
            ],

            "Legumes": [
                {
                    "name": "Chickpeas",
                    "calories": 164,
                    "protein": 8.9,
                    "carbohydrates": 27.4,
                    "fat": 2.6,
                    "fiber": 7.6,
                },
                {
                    "name": "Lentils",
                    "calories": 116,
                    "protein": 9.0,
                    "carbohydrates": 20.1,
                    "fat": 0.4,
                    "fiber": 7.9,
                },
            ],

            "Nuts": [
                {
                    "name": "Peanuts",
                    "calories": 567,
                    "protein": 25.8,
                    "carbohydrates": 16.1,
                    "fat": 49.2,
                    "fiber": 8.5,
                },
            ],
        }

        created_count = 0

        for category_name, items in foods_data.items():

            category, _ = FoodCategory.objects.get_or_create(
                name=category_name
            )

            for item in items:

                food, created = Food.objects.update_or_create(
                    name=item["name"],
                    defaults={
                        "category": category,
                        "calories": item["calories"],
                        "protein": item["protein"],
                        "carbohydrates": item["carbohydrates"],
                        "fat": item["fat"],
                        "fiber": item["fiber"],
                        "source": "Manual",
                        "is_vegetarian": True,
                        "is_active": True,
                    }
                )

                if created:
                    created_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully loaded foods. "
                f"New foods created: {created_count}"
            )
        )