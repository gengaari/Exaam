from django import forms
from django.core.exceptions import ValidationError
from datetime import datetime, date
import re 

class SignUpForm(forms.Form) :
    first_name = forms.CharField(
        min_length = 2, 
        max_length= 6, 
        label="Name", 
        error_messages={
            'required': 'Нужно ввести имя',
            'min_length' : 'Имя не должно иметь не меньше 2 символов',
            'max_length': 'Имя не должно превышать 64 символы'
        })
    
    last_name = forms.CharField(
        min_length = 2, 
        max_length = 6, 
        label="Surname",
        error_messages={
            'required': 'Нужно ввести фамилию',
            'min_length' : 'Фамилие не должно иметь не меньше 2 символов',
            'max_length': 'Фамилие не должно превышать 64 символы'
        })
    
    phone = forms.CharField(
        min_length = 10,
        max_length = 13,
        label = "Phone",
        error_messages={
            'required': 'Введите номер телефона',
            'min_length': 'Номер должен содержать 10 символов',
            'max_length': 'Номер должен быть не больше 13 символов'
        })
    
    email = forms.CharField(
        min_length = 6, 
        max_length = 128, 
        label = "E-mail",
        error_messages={
            'required': 'Нужно ввести E-mail',
            'min_length' : 'Почта не должна иметь не меньше 6 символов',
            'max_length': 'Фамилие не должно превышать 128 символов'
        })
    
    birthdate = forms.CharField(
        required=False,
        label="Дата рождения"
    )

    login = forms.CharField(
        min_length = 3, 
        max_length = 32, 
        label = "Login",
        error_messages={
            'required': 'Нужно ввести логин',
            'min_length' : 'Логин не должен иметь не меньше 3 символов',
            'max_length': 'Логин не должен превышать 32 символа'
        })
    
    password = forms.CharField(
        widget = forms.PasswordInput(),
        error_messages={
            'required' : "Нужно ввести пароль"
        }
    )

    repeat = forms.CharField( widget = forms.PasswordInput(), required=False)

    is_agree = forms.BooleanField(
        help_text= "I agree",
        error_messages={
            'required' : "Вы должны согласиться с политикой сайта"
        }
    )
    
    def clean_phone(self):
        phone = self.cleaned_data['phone']
        if ":" in phone:
            raise ValidationError("Телефон не должен содержать ':'")
        if not re.fullmatch(r"[0-9+()-]+", phone):
            raise ValidationError("Телефон может содержать только цифры и символы + - ( )")
        return phone

    def clean_email(self):
        email = self.cleaned_data['email']
        if ":" in email:
            raise ValidationError("E-mail не должен содержать ':'")
        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            raise ValidationError("Некорректный формат email")
        return email

    def clean_login(self):
        login = self.cleaned_data['login']
        if ":" in login:
            raise ValidationError("Логин не должен содержать ':'")
        if " " in login:
            raise ValidationError("Логин не должен содержать пробелы")
        return login

    def clean_birthdate(self):
        birthdate_raw = self.cleaned_data['birthdate']
        if not birthdate_raw:
            return birthdate_raw
        try:
            birth = datetime.strptime(birthdate_raw, "%Y-%m-%d").date()
        except:
            raise ValidationError("Неверный формат даты (нужно YYYY-MM-DD)")
        if birth >= date.today():
            raise ValidationError("Дата рождения должна быть в прошлом")
        min_age = 10
        today = date.today()
        age = today.year - birth.year - ((today.month, today.day) < (birth.month, birth.day))
        if age < min_age:
            raise ValidationError(f"Минимальный возраст — {min_age} лет")
        return birthdate_raw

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

