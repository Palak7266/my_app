from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('test/',views.test,name='test'),
    path('show/',views.show,name='show'),
    path('abcd/',views.abcd,name='abcd'),
    path('Palak/',views.Palak,name='Palak'),
    path('myfirst/',views.myfirst,name='myfirst'),
    path('allmembers/',views.allmembers,name='allmembers'),
    path('numbers/',views.numbers_view,name='numbers'),
    path('form/',views.form,name='form'),
    path('Values'views.Values,name='Values'),
    
]





