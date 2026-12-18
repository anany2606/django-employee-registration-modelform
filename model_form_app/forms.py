from django import forms
from model_form_app import models

class EMP_FORM(forms.ModelForm):
    class Meta:             # including the model takes place.
        model = models.EMP
        # fields = ['Name','Age'] # if you want to include only particular fields use list.
        fields = '__all__'