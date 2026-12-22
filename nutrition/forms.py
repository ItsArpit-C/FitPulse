from django import forms
from .models import FoodLog, Food


class FoodLogForm(forms.ModelForm):

    class Meta:
        model = FoodLog

        fields = [
            'food',
            'quantity_grams',
            'meal_type',
        ]

        widgets = {

            'food': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),

            'quantity_grams': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter quantity in grams',
                    'min': '1',
                    'step': '1',
                }
            ),

            'meal_type': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),
        }

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        self.fields['food'].queryset = Food.objects.filter(
            is_active=True
        )