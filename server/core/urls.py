from tkinter .font import names
from django.urls import path
from .views import home, home2, hello, hello2, numbers, numbers2, numbers3, random_numbers, test_redirect


urlpatterns = [
    path('home/', home),
    path('home2/', home2, name='h_page2'),
    path('hello/', hello),
    path('hello2/', hello2),
    path('numbers/<number>', numbers),
    path('numbers2/<number>', numbers2),
    path('numbers3/', numbers3, name='num3'),
    path('random_numbers/<int:start>/<int:end>/<int:turns>', random_numbers, name='random'),
    path('test_redirect/', test_redirect, name='redirect'),


    ]