from django import forms
from django.core.exceptions import ValidationError
from datetime import date, datetime, time
import re

class DeliveryForm(forms.Form):
    first_name = forms.CharField(
        min_length=2,
        max_length=64,
        label="First",
        error_messages={
            'required': 'Введите имя',
            'min_length': 'Имя слишком короткое',
            'max_length': 'Имя слишком длинное'
        }
    )

    last_name = forms.CharField(
        min_length=2,
        max_length=64,
        label="Last",
        error_messages={
            'required': 'Введите фамилию',
            'min_length': 'Фамилия слишком короткая',
            'max_length': 'Фамилия слишком длинная'
        }
    )

    street = forms.CharField(label="Street Address", error_messages={'required': 'Введите улицу'})
    street2 = forms.CharField(label="Street Address Line 2", required=False)
    city = forms.CharField(label="City", error_messages={'required': 'Введите город'})
    region = forms.CharField(label="Region", error_messages={'required': 'Введите регион'})

    postal = forms.CharField(
        label="Postal / Zip Code",
        error_messages={'required': 'Введите ZIP-код'}
    )

    country = forms.ChoiceField(
        choices=[
            ("Ukraine", "Ukraine"),
            ("Poland", "Poland"),
            ("Czech Republic", "Czech Republic")
        ],
        label="Country"
    )

    delivery_date = forms.DateField(
        label="Date of Delivery",
        widget=forms.DateInput(attrs={'type': 'date'}),
        error_messages={'invalid': 'Введите корректную дату'}
    )

    delivery_time = forms.TimeField(
        label="Time of Delivery",
        widget=forms.TimeInput(attrs={'type': 'time'}),
        error_messages={'invalid': 'Введите корректное время'}
    )

    signature = forms.CharField(
        label="Signature",
        error_messages={'required': 'Введите подпись'}
    )

    def clean(self):
            cleaned = super().clean()

            for field in ["first_name", "last_name", "city", "region", "street"]:
                val = cleaned.get(field)
                if val:
                    if not val[0].isupper():
                        self.add_error(field, "Должно начинаться с заглавной буквы")

                    if any(ch.isdigit() for ch in val):
                        self.add_error(field, "Не должно содержать цифры")

            postal = cleaned.get("postal")
            if postal and not re.match(r"^\d{4,10}$", postal):
                self.add_error("postal", "ZIP-код должен содержать только цифры")

            d = cleaned.get("delivery_date")
            if d:
                tomorrow = date.today().toordinal() + 1
                if d.toordinal() < tomorrow:
                    self.add_error("delivery_date", "Дата должна быть минимум на следующий день")

            t = cleaned.get("delivery_time")
            if t:
                start = time(9, 0)
                end = time(18, 0)
                if not (start <= t <= end):
                    self.add_error("delivery_time", "Время должно быть в пределах 09:00–18:00")

            signature = cleaned.get("signature")
            if signature and len(signature) < 3:
                self.add_error("signature", "Подпись слишком короткая")

            return cleaned       