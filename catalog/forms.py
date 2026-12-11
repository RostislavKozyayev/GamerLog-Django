from django import forms

from .models import Game


class GameForm(forms.ModelForm):
    class Meta:
        model = Game
        fields = [  # noqa: RUF012
            "title",
            "developer",
            "genres",
            "release_year",
            "metacritic_score",
            "platform",
            "is_released",
            "image_url",
            "description",
        ]
        widgets = {  # noqa: RUF012
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "developer": forms.Select(attrs={"class": "form-select"}),
            "genres": forms.SelectMultiple(attrs={"class": "form-select", "size": "4"}),
            "release_year": forms.NumberInput(attrs={"class": "form-control"}),
            "metacritic_score": forms.NumberInput(attrs={"class": "form-control"}),
            "platform": forms.TextInput(attrs={"class": "form-control"}),
            "is_released": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "image_url": forms.URLInput(
                attrs={"class": "form-control", "placeholder": "https://..."}
            ),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
        }
