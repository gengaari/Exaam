from django import forms
from django.core.exceptions import ValidationError
import re 

class StyledForm(forms.Form) :
    first_name = forms.CharField(
        min_length = 2, 
        max_length= 6, 
        label= "Name", 
        error_messages={
            'required': 'Нужно ввести имя',
            'min_length' : 'Имя не должно иметь не меньше 2 символов',
            'max_length': 'Имя не должно превышать 64 символы'
        })
    last_name = forms.CharField(
        min_length = 2, 
        max_length = 6, 
        label = "Surname",
        error_messages={
            'required': 'Нужно ввести фамилию',
            'min_length' : 'Фамилие не должно иметь не меньше 2 символов',
            'max_length': 'Фамилие не должно превышать 64 символы'
        })
    
    password = forms.CharField(
        widget = forms.PasswordInput(),
        error_messages={
            'required' : "Нужно ввести пароль"
        }
    )

    phone = forms.CharField(
        min_length=10,
        max_length=10,
        label="Phone",
        error_messages={
            'required': 'Введите номер телефона',
            'min_length': 'Номер должен содержать 10 символов',
            'max_length': 'Номер должен содержать 10 символов'
        }
    )

    repeat = forms.CharField( widget = forms.PasswordInput(), required=False)

    is_agree = forms.BooleanField(
        help_text= "I agree",
        error_messages={
            'required' : "Вы должны согласиться с политикой сайта"
        }
    )
    
    def clean(self):
        cleaned_data = super().clean()
        if 'password' in cleaned_data :
            password = cleaned_data['password']
            if len(password) < 4 :
                self.add_error("password", ValidationError("Парль дожен иметь хотя бы 4 символа"))
            if not re.search(r"\d", password) :
                self.add_error(
                    "password",
                    ValidationError("Пароль должен иметь хотя бы 1 цифру")
                )
            if not re.search(r"\W", password) :
                self.add_error(
                    "password",
                    ValidationError("Пароль должен иметь хотя бы 1 спец. символ")
                )

        if 'repeat' in cleaned_data :
            repeat = cleaned_data['repeat']
            if repeat != cleaned_data.get('password', '') :
                self.add_error(
                    'repeat', 
                    ValidationError("Повтор не совпадает с паролем")
                )

        if 'first_name' in cleaned_data : 
            first_name = cleaned_data['first_name']
            if re.search(r"\d", first_name) :
                self.add_error('first_name', ValidationError("В имени без цифр"))

        return cleaned_data
