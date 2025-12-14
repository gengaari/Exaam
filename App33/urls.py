from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('hello/', views.hello, name="hello"),
    path('layouting/', views.layouting, name='layouting'),
    path('models/', views.models, name='models'),
    path('clonning/', views.clonning, name='clonning'),
    path('auth/', views.auth, name='auth'),
    path('statics/', views.statics, name='statics'),
    path('seed/', views.seed, name='seed'),
    path('signup/', views.signup, name='signup'),
    path('privacy/', views.privacy, name='privacy'),
    path('about/', views.about, name='about'),
    path('lottery/', views.lottery, name='lottery'),
    path('forms/', views.forms, name='forms'),
    path('forms-styled/', views.forms_styled, name='forms-styled'),
    path('forms-delivery/', views.forms_delivery, name='forms-delivery'),
    path('item-create/', views.item_create, name='item-create'),
    path('params/', views.params, name='params'),
    path('test/', views.test, name='test'),
    path('invalid-scheme/', views.invalid_scheme, name='invalid_scheme'),
]
