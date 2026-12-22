from django import forms
from .models import Profile, WeightLog


class ProfileForm(forms.ModelForm):

    class Meta:
        model = Profile

        fields = [
            'age',
            'gender',
            'height',
            'weight',
            'goal',
            'preferred_foods'
        ]

        widgets = {
            'age': forms.NumberInput(
                attrs={'class': 'form-control'}
            ),

            'gender': forms.Select(
                attrs={'class': 'form-select'}
            ),

            'height': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Height in cm'
                }
            ),

            'weight': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Weight in kg'
                }
            ),

            'goal': forms.Select(
                attrs={'class': 'form-select'}
            ),

            'preferred_foods': forms.SelectMultiple(
                attrs={
                    'class': 'form-select',
                    'size': 6
                }
            ),
        }

    def clean_age(self):
        age = self.cleaned_data['age']

        if age < 18 or age > 100:
            raise forms.ValidationError(
                "Age must be between 18 and 100."
            )

        return age

    def clean_height(self):
        height = self.cleaned_data['height']

        if height < 100 or height > 250:
            raise forms.ValidationError(
                "Enter a valid height between 100 and 250 cm."
            )

        return height

    def clean_weight(self):
        weight = self.cleaned_data['weight']

        if weight < 20 or weight > 300:
            raise forms.ValidationError(
                "Enter a valid weight between 20 and 300 kg."
            )

        return weight




class WeightLogForm(forms.ModelForm):

    class Meta:
        model = WeightLog

        fields = ['weight']

        widgets = {
            'weight': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter weight in kg',
                    'step': '0.1',
                    'min': '20',
                }
            )
        }