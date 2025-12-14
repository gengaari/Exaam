from django import forms

class ItemForm(forms.Form):
    title = forms.CharField(
        max_length=100,
        label="Назва товару",
        error_messages={
            "required": "Це поле обов'язкове",
            "max_length": "Назва занадто довга"
        }
    )

    price = forms.DecimalField(
        max_digits=8,
        decimal_places=2,
        label="Ціна",
        error_messages={
            "required": "Вкажіть ціну",
        }
    )

    description = forms.CharField(
        label="Опис",
        widget=forms.Textarea(attrs={"rows": 4}),
        required=False
    )
