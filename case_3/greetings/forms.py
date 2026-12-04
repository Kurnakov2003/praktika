from django import forms
from .models import UserName


class NameForm(forms.ModelForm):
    class Meta:
        model = UserName
        fields = ["name"]
        labels = {"name": "Ваше имя"}
        widgets = {"name": forms.TextInput(attrs={
            "placeholder": "Введите имя",
            "autocomplete": "given-name",
            "autofocus": True,
        })}
        error_messages = {"name": {
            "required": "Введите имя: поле не должно быть пустым.",
            "max_length": "Имя должно содержать не более 100 символов.",
        }}
