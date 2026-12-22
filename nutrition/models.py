from django.db import models



class FoodCategory(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    description = models.TextField(
        blank=True
    )

    def __str__(self):
        return self.name

class Food(models.Model):

    SOURCE_CHOICES = [
        ('USDA', 'USDA Food Data Central'),
        ('IFCT', 'IFCT 2017'),
        ('Manual', 'Manually entered'),
    ]

    name = models.CharField(
        max_length=150
    )

    category = models.ForeignKey(
        FoodCategory,
        on_delete=models.CASCADE,
        related_name='foods'
    )

    calories = models.DecimalField(
        max_digits=7,
        decimal_places=2,
        help_text="Calories per 100 grams"
    )

    protein = models.DecimalField(
        max_digits=7,
        decimal_places=2,
        help_text="Protein per 100 grams"
    )

    carbohydrates = models.DecimalField(
        max_digits=7,
        decimal_places=2,
        help_text="Carbohydrates per 100 grams"
    )

    fat = models.DecimalField(
        max_digits=7,
        decimal_places=2,
        help_text="Fat per 100 grams"
    )

    fiber = models.DecimalField(
        max_digits=7,
        decimal_places=2,
        default=0,
        help_text="Fiber per 100 grams"
    )

    source = models.CharField(
        max_length=10,
        choices=SOURCE_CHOICES,
        default='Manual'
    )

    source_reference = models.CharField(
        max_length=200,
        blank=True
    )

    is_vegetarian = models.BooleanField(
        default=True
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.name

    def nutrients_for(self, grams):

        multiplier = grams / 100

        return {
            'calories': round(float(self.calories) * multiplier, 2),
            'protein': round(float(self.protein) * multiplier, 2),
            'carbohydrates': round(float(self.carbohydrates) * multiplier, 2),
            'fat': round(float(self.fat) * multiplier, 2),
            'fiber': round(float(self.fiber) * multiplier, 2),
        }



from django.contrib.auth.models import User 
class FoodLog(models.Model):

    MEAL_CHOICES = [
        ('breakfast', 'Breakfast'),
        ('lunch', 'Lunch'),
        ('dinner', 'Dinner'),
        ('snack', 'Snack'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='food_logs'
    )

    food = models.ForeignKey(
        Food,
        on_delete=models.CASCADE,
        related_name='logs'
    )

    quantity_grams = models.DecimalField(
        max_digits=7,
        decimal_places=2
    )

    meal_type = models.CharField(
        max_length=20,
        choices=MEAL_CHOICES
    )

    date = models.DateField(
        auto_now_add=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.user.username} - {self.food.name}"

    @property
    def nutrients(self):
        return self.food.nutrients_for(
            float(self.quantity_grams)
        )