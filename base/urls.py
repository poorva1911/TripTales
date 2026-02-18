
# Create your tests here.
from django.urls import path

from . import controller  # Import your views

urlpatterns = [
    path('', controller.home , name='home'),  # Example URL pattern
    path('index', controller.index, name='index'), # Example URL pattern
    path('signin', controller.signin, name='signin'),
    path('login', controller.login, name='login'),
    path("deal", controller.deal, name='deal'),
    
]
