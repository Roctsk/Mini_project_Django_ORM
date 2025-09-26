from django import forms
from rewievs.models import Review


class ReviewsForm(forms.ModelForm):
    class Meta():
        model = Review
        fields = ["author","text","raiting"]
