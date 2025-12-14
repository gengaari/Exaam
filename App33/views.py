from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

# Create your views here.
from django.http import HttpResponse, HttpResponseNotAllowed, JsonResponse
from django.template import loader
from datetime import datetime

from .forms.demo_form import DemoForm
from .forms.styled_form import StyledForm
from .forms.delivery_form import DeliveryForm
from .forms.item_form import ItemForm
from .forms.signup_form import SignUpForm

from .helper import *
from .models import *
import random
import base64, uuid
import binascii

# технічно представлення - це функції, які приймають
# запит (request) та формують відповідь (response)
def hello(request) :
    return HttpResponse("Hello, world!")

def home(request) :
    now = datetime.now()
    hour = now.hour 

    template = loader.get_template('home.html')
    context = {
        'x': 10,
        'y': 20,
        'page_title': 'домашня',
        'page_header': 'Розробка вебдодаткiв',
        'page_header': 'Домашня сторiнка',
        'current_time': datetime.now().strftime("%H:%M:%S"),
    }
    return HttpResponse( template.render(context, request) )

def layouting(request):
    template = loader.get_template('layouting.html')
    return HttpResponse( template.render() )

def models(request):
    template = loader.get_template('models.html')
    return HttpResponse( template.render(request=request) )

def params(request):
    context = {
        'params': str(request.GET),
        'user': request.GET.get('user', 'Nothing'),
        'q': request.GET.get('q', 'Nothing'),
    }
    about = request.GET.get('about', None)
    if about == 'GET' :
        context['about_get'] = " метод не має тіла і вживається як запит на читання "
    elif about == 'POST' :
        context['about_post'] = " метод може мати тіло і вживається як запит на створення "
    elif about == 'PUT' :
        context['about_put'] = " метод зазвичай використовується для повного оновлення ресурсу "
    elif about == 'PATCH' :
        context['about_patch'] = " метод використовується для часткового оновлення ресурсу "
    elif about == 'DELETE' :
        context['about_delete'] = " метод використовується для видалення ресурсу "

    template = loader.get_template('params.html')
    return HttpResponse( template.render(context) )

def auth(request):
    authHeader = request.headers.get("Authorization")
    if not authHeader :
        return HttpResponse("Missing 'Authorization' here", status=401)
    authScheme = "Basic "
    if not authHeader.startswith(authScheme):
        return HttpResponse("Invalid 'Authorization' scheme", status=401)
    credentials = authHeader[len(authScheme):]
    if len(credentials) < 4 :
        return HttpResponse("Credentials too short", status=401)
    try :
        user_pass = base64.b64decode(credentials).decode()
    except binascii.Error as err:
        return HttpResponse("Credentials decode error" + str(err), status=401)
    parts = user_pass.split(':', 1)
    if len(parts) != 2 :
        return HttpResponse("User-pass decode error", status=401)
    login,password = parts
    try :
        access = Access.objects.get(login=login)
    except Access.DoesNotExist:
        return HttpResponse("Authorization rejected", status=401)
    _salt = access.salt
    _dk = dk(password, _salt)
    if _dk != access.dk :
        return HttpResponse("Authorization rejected.", status=401)
    access.token = str(uuid.uuid4())
    access.token_dt = datetime.now()
    access.save()
    return HttpResponse(access.token, status=200)

def clonning(request):
    template = loader.get_template('clonning.html')
    return HttpResponse( template.render() )

def statics(request):
    template = loader.get_template('statics.html')
    return HttpResponse( template.render() )

@csrf_exempt
def test(request):
    auth_header = request.headers.get("Authorization")
    if not auth_header:
        return HttpResponse("Missing Authorization header", status=401)

    auth_scheme = "Bearer "
    if not auth_header.startswith(auth_scheme):
        return HttpResponse("Invalid Authorization scheme", status=401)
    
    token = auth_header[len(auth_scheme):]
    if len(token) != 36:
        return HttpResponse("Invalid token length", status=403)
    
    try:
        access = Access.objects.get(token=token)
    except Access.DoesNotExist:
        return HttpResponse("Token not found", status=403)

    return HttpResponse(f"Test works!", status=200)

@csrf_exempt
def seed(request):
    if request.method == 'PATCH' :
        res = {
            "guest": "",
            "admin-role": "",
            "admin-user": ""
        }
        try :
            guest = Role.objects.get(name="Self registered")
        except Role.DoesNotExist :
            guest = Role()
            guest.name = "Self registered"
            guest.create_level = guest.read_level = guest.update_level = guest.delete_level = 0
            guest.save()
            res["guest"] = "created"
        else :
            res["guest"] = "ignored"

        try : 
            admin = Role.objects.get(name="Root Administrator")
        except Role.DoesNotExist :
            admin = Role()
            admin.name = "Root Administrator"
            admin.create_level = admin.read_level = admin.update_level = admin.delete_level = 1
            admin.save()
            res["admin-role"] = "created"
        else :
            res["admin-role"] = "ignored"

        try : 
            admin = User.objects.get(first_name="Default", last_name="Administrator")
        except User.DoesNotExist :
            admin = User()
            admin.first_name = "Default"
            admin.last_name = "Administrator"
            admin.email = "admin@change.me"
            admin.phone = "00000000000"
            admin.save()
            res["admin-user"] = "created"
        else :
            res["admin-user"] = "ignored"

        try : 
            admin_access = Access.objects.get(user=admin)
        except Access.DoesNotExist :
            admin_access = Access()
            res["admin-access"] = "created"
        else :
            res["admin-access"] = "updated"
        _salt = salt()
        _dk = dk('root', _salt)
        admin_access.user = admin
        admin_access.role = Role.objects.get(name="Root Administrator")
        admin_access.login = "admin"
        admin_access.salt = _salt
        admin_access.dk = _dk
        admin_access.save()

        try:
            guest_user = User.objects.get(first_name="Guest", last_name="User")
        except User.DoesNotExist:
            guest_user = User()
            guest_user.first_name = "Guest"
            guest_user.last_name = "User"
            guest_user.email = "guest@change.me"
            guest_user.phone = "00000000001"
            guest_user.save()
            res["guest-user"] = "created"
        else:
            res["guest-user"] = "ignored"

        try:
            guest_access = Access.objects.get(user=guest_user)
        except Access.DoesNotExist:
            guest_access = Access()
            res["guest-access"] = "created"
        else:
            res["guest-access"] = "updated"

        _salt = salt()
        _dk = dk("guest", _salt)

        guest_access.user = guest_user
        guest_access.role = Role.objects.get(name="Self registered")
        guest_access.login = "guest"
        guest_access.salt = _salt
        guest_access.dk = _dk
        guest_access.save()

        return JsonResponse(res)
    
    else : 
        template = loader.get_template('seed.html')
        return HttpResponse( template.render() )

def signup(request):
    template = loader.get_template('signup.html')
    if request.method == 'GET' : 
        context = {
            'form' : SignUpForm()
        }
    elif request.method == 'POST' :
        form = SignUpForm(request.POST)

        context = {
            'form' : form,
            'is_ok' : form.is_valid()
        }

        if form.is_valid():

            form_data = form.cleaned_data
            _salt = salt()
            _dk = dk(form_data['password'], _salt)

            user = User()
            user.first_name = form_data['first_name']
            user.last_name = form_data['last_name']
            user.email = form_data['email']
            user.phone = form_data['phone']
            user.birthdate = form_data['birthdate']
            user.save()

            user_access = Access()
            user_access.user = user
            user_access.role = Role.objects.get(name="Self registered")
            user_access.login = form_data['login']
            user_access.salt = _salt
            user_access.dk = _dk
            user_access.save()

            context['user'] = user
            context['user_access'] = user_access

    # context['salt'] = salt()
    # context['dk'] = dk("123", "456")
    return HttpResponse( template.render(request=request, context=context) )

def privacy(request):
    template = loader.get_template('privacy.html')
    return HttpResponse( template.render() )

def about(request):
    template = loader.get_template('about.html')
    return HttpResponse( template.render() )

def forms(request):
    if request.method == 'GET' : 
        template = loader.get_template('forms.html')
        context = {
            'form' : DemoForm()
        }
    elif request.method == 'POST' :
        form = DemoForm(request.POST)
        context = {
            'form' : form
        }
    return HttpResponse( template.render(context=context, request=request ))

def forms_styled(request):
    template = loader.get_template('forms_styled.html')
    if request.method == 'GET' : 
        context = {
            'form' : StyledForm()
        }
    elif request.method == 'POST' :
        form = StyledForm(request.POST)
        context = {
            'form' : form
        }
    return HttpResponse( template.render(context=context, request=request) )

def forms_delivery(request):
    if request.method == "GET":
        form = DeliveryForm()
        template = loader.get_template("forms_delivery.html")
        return HttpResponse(template.render({"form": form}, request))

    elif request.method == "POST":
        form = DeliveryForm(request.POST)

        if form.is_valid():
            template = loader.get_template("success_delivery.html")
            return HttpResponse(template.render({"data": form.cleaned_data}, request))

        else:
            template = loader.get_template("forms_delivery.html")
            return HttpResponse(template.render({"form": form}, request))

def lottery(request):
    template = loader.get_template('lottery.html')
    numbers = random.sample(range(1, 43), 6)
    context = {
        'numbers': numbers
    }
    return HttpResponse( template.render(context, request) )

def item_create(request):
    template = loader.get_template("item_form.html")
    if request.method == "GET":
        context = { "form": ItemForm() }
    elif request.method == "POST":
        form = ItemForm(request.POST)
        if form.is_valid():
            success_template = loader.get_template("item_success.html")
            return HttpResponse(success_template.render({"data": form.cleaned_data}, request))
        context = { "form": form }

    return HttpResponse(template.render(context, request))

@csrf_exempt
def invalid_scheme(request):
    return HttpResponse("Invalid Authorization scheme", status=401)